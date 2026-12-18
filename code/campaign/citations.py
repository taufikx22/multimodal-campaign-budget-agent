class Registry:
    def __init__(self):
        self.records = {}

    def add(self, kind, row, key):
        source = row[key]
        if source in self.records and self.records[source] != (kind, row):
            raise ValueError("Ambiguous source ID")
        self.records[source] = (kind, row)

    def resolve(self, source_id):
        if source_id not in self.records:
            raise ValueError("Source unavailable in case at cutoff")
        kind, record = self.records[source_id]
        return dict(source_id=source_id, kind=kind, record=record)
