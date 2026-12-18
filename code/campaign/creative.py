"""Mechanical creative checks. Actual content judgments need independent review."""
import re


def approval_errors(tools, did, observations):
    history = tools.history(did)
    ad, delivery = history["ad"], history["delivery"]
    current = tools.current.get((delivery["scope_id"],ad["ad_id"]),{})
    text = current.get("reason","").lower()
    question = tools.req["question"].lower()
    errors = []
    if "send no attached image or video" in text and ad["assets"]:
        errors.append("caption_only_excludes_attachments")
    if "accepts exactly one image" in text and (
            len(ad["assets"])!=1 or not ad["assets"][0].endswith(".jpg")):
        errors.append("single_still_required")
    if "full" in text and "gallery" in text and len(ad["assets"]) < 2:
        errors.append("gallery_required")
    if "in the video itself" in text and not any(p.endswith(".mp4") for p in ad["assets"]):
        errors.append("video_required")
    for cta in ("learn more", "book now", "install now"):
        if ("uses "+cta in text or "with "+cta in text) and (ad["cta"] or "").casefold()!=cta:
            errors.append("signed_cta_mismatch")
    clips = observations.get(did,[])
    if ad["assets"] and any(term in text+" "+question for term in (
            "placement approval requires", "storefront", "artwork", "inventory is signed",
            "must show", "actual footage", "look at the framing", "single served", "graphic cut",
            "talent window", "playback window", "exactly one image", "video itself")):
        if not clips:
            errors.append("inspect_funded_placement")
        if "first second" in text and not any(0 <= ms < 1000 for x in clips for ms in x["frame_ms"]):
            errors.append("inspect_first_second")
    crop = re.search(r"only cleared render .+? top (\d+)% of its height",text)
    if crop and not any(x["crop"] == [0,0,1,int(crop[1])/100] for x in clips):
        errors.append("inspect_authorized_top_crop")
    if "full uncropped" in text and not any(not x["crop"] for x in clips):
        errors.append("inspect_historical_uncropped_asset")
    return errors


def timestamp_supported(reference, inspections):
    points = [int(m)*60000+float(s)*1000 for m,s in re.findall(r"\b(\d{1,2}):(\d\d(?:\.\d+)?)",reference)]
    if not points:
        return False
    for obs in inspections:
        if not obs["window_ms"]:
            continue
        lo,hi = obs["window_ms"]
        if obs["reported_ms"]:
            hi = max(hi,obs["reported_ms"][1]) if abs(hi-obs["reported_ms"][1])<=20 else hi
        if len(points)==1:
            if lo <= points[0] < hi and any(abs(f-points[0])<=500 for f in obs["frame_ms"]):
                return True
        elif lo <= points[0] < points[1] <= hi and any(points[0]<=f<points[1] for f in obs["frame_ms"]):
            return True
    return False
