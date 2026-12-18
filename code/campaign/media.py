"""On-demand inspection. Times and bounds refer to the original stream."""
import hashlib
import io
import wave
from fractions import Fraction
from math import ceil

import av

from .provider import compact, parse
from .tools import STRING, obj, validate

INT = {"type": "integer", "minimum": 0}
MEDIA = {"description": "Inspect actual asset by delivery. panel zero-based. Original [start_ms,end_ms), 1-12 frames. Optional normalized crop [left,top,right,bottom]. audio requests synchronized sound.",
         "parameters": obj(dict(delivery_id=STRING, panel=INT, start_ms=INT, end_ms=INT,
                                frames=INT, audio={"type": "boolean"},
                                crop={"type": "array", "items": {"type": "number", "minimum": 0}}))}
MEDIA["parameters"]["required"] = ["delivery_id"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def picture(frame, crop):
    if crop:
        if len(crop) != 4 or not (0 <= crop[0] < crop[2] <= 1 and 0 <= crop[1] < crop[3] <= 1):
            raise ValueError("Invalid normalized crop")
        rgb = frame.reformat(format="rgb24")
        x, y, right, bottom = [int(v * dim) for v, dim in zip(crop, [rgb.width, rgb.height]*2)]
        if right == x or bottom == y:
            raise ValueError("Empty crop")
        frame = av.VideoFrame(right-x, bottom-y, "rgb24")
        src, dst = rgb.planes[0], frame.planes[0]
        data = memoryview(src)
        target = memoryview(dst)
        for i in range(frame.height):
            a, b = (y+i)*src.line_size + 3*x, i*dst.line_size
            target[b:b+3*frame.width] = data[a:a+3*frame.width]
    scale = min(1, 1280/max(frame.width, frame.height))
    enc = av.CodecContext.create("mjpeg", "w")
    enc.width, enc.height = max(2, int(frame.width*scale)), max(2, int(frame.height*scale))
    enc.pix_fmt, enc.time_base = "yuvj420p", Fraction(1, 25)
    img = frame.reformat(width=enc.width, height=enc.height, format=enc.pix_fmt)
    img.pts = 0
    return bytes(enc.encode(img)[0])


def sound(path, start, end):
    samples = bytearray()
    first = None
    with av.open(str(path)) as stream:
        if not stream.streams.audio:
            raise ValueError("No audio track")
        convert = av.AudioResampler(format="s16", layout="mono", rate=16000)
        for raw in stream.decode(audio=0):
            if raw.time is not None and raw.time * 1000 >= end + 100:
                break
            for frame in convert.resample(raw):
                if frame.pts is None:
                    raise ValueError("Missing audio timestamp")
                base = round(frame.pts*frame.time_base*16000)
                left = max(start*16 - base, 0)
                right = min(end*16 - base, frame.samples)
                if right > left:
                    if first is None:
                        first = base + left
                    if abs(base+left-first-len(samples)//2) > 1:
                        raise ValueError("Discontinuous audio")
                    samples.extend(bytes(frame.planes[0])[left*2:right*2])
    if not samples:
        raise ValueError("No audio in window")
    buf = io.BytesIO()
    with wave.open(buf, "wb") as out:
        out.setparams((1, 2, 16000, 0, "NONE", "NONE"))
        out.writeframes(samples)
    return buf.getvalue(), [first/16, (first+len(samples)//2)/16]


def extract(path, bounds, start_ms=None, end_ms=None, frames=5, crop=None, audio=False):
    if not 1 <= frames <= 12:
        raise ValueError("Invalid frame count")
    video = path.suffix.lower() == ".mp4"
    parts, times = [], []
    with av.open(str(path)) as stream:
        track = stream.streams.video[0]
        if not video:
            if audio or start_ms is not None or end_ms is not None:
                raise ValueError("Image has no playback window")
            parts.append(dict(mime="image/jpeg", bytes=picture(next(stream.decode(video=0)), crop)))
            window = None
        else:
            duration = ceil(track.duration*track.time_base*1000)
            lo, hi = bounds or (0, duration)
            start = lo if start_ms is None else start_ms
            end = hi if end_ms is None else end_ms
            if not lo <= start < end <= hi or start >= duration:
                raise ValueError("Outside delivery window")
            end = min(end, duration)
            window = [start, end]
            targets = [start+(end-start)*i/frames for i in range(frames)]
            stream.seek(int(Fraction(start, 1000)/track.time_base), stream=track)
            for f in stream.decode(video=0):
                ms = f.pts*f.time_base*1000
                if ms >= end:
                    break
                if ms < targets[len(times)]:
                    continue
                times.append(round(float(ms), 4))
                parts.extend([dict(text=f"Original frame at {times[-1]} ms"),
                              dict(mime="image/jpeg", bytes=picture(f, crop))])
                if len(times) == frames:
                    break
            if not times:
                raise ValueError("No decoded frame inside interval")
    interval = None
    if audio:
        wav, interval = sound(path, *window)
        parts.extend([dict(text=f"Audio interval ms {interval}"), dict(mime="audio/wav", bytes=wav)])
    return dict(frame_ms=times, window_ms=window, audio_ms=interval, crop=crop), parts


def inspect(tools, args, run, case):
    validate(args, MEDIA["parameters"])
    did = args["delivery_id"]
    info = tools.segments(did)
    panel = args.get("panel", 0)
    if panel >= len(info["assets"]):
        raise ValueError("Panel unavailable")
    path = run.archive.root / info["assets"][panel]
    options = {k: v for k, v in args.items() if k not in ("delivery_id", "panel")}
    bounds = info["extent_ms"]
    intervals = [(r["segment_start_ms"], r["segment_end_ms"]) for r in info["segments"]]
    if intervals:
        start, end = options.get("start_ms", bounds[0]), options.get("end_ms", bounds[1])
        cursor = start
        for a, b in intervals:
            if a <= cursor:
                cursor = max(cursor, b)
        if cursor < end:
            raise ValueError("Gap in reported playback")
    if options.get("audio") and "audio" not in run.providers["media"].capabilities:
        raise ValueError("Audio unsupported")
    meta, parts = extract(path, bounds, **options)
    identity = dict(content=digest(path.read_bytes()), bounds=bounds, intervals=intervals,
                    selection=options, actual=meta, version=run.version,
                    model=run.cfg["roles"]["media"], prompt=digest(run.prompts["media"].encode()))
    key = digest(compact(identity).encode())
    record = run.cached(key)
    run.record(case, "media_cache", key=key, hit=record is not None, identity=identity)
    if record is None:
        reply = run.infer(case, "media", [{"parts": parts}])
        record = parse(reply.text)
        if (reply.finish != "STOP" or not isinstance(record, dict)
                or not isinstance(record.get("observations"), list) or not record["observations"]
                or not all(isinstance(x, str) and x.strip() for x in record["observations"])
                or not isinstance(record.get("uncertainty"), str)):
            raise ValueError("Invalid observations")
        record = dict(observations=record["observations"], uncertainty=record["uncertainty"],
                      model_version=reply.version, request_id=reply.request_id)
        run.cache(key, record)
    return dict(delivery_id=did, ad_id=info["ad_id"], panel=panel, reported_ms=bounds,
                segment_ids=[r["segment_report_id"] for r in info["segments"]],
                observation_key=key, model_observation=record, **meta)
