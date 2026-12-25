# === Stage 64: Индексы по полям ===
# Project: SoilTests
from bisect import bisect_left, bisect_right

class SoilAreaIndex:
    def __init__(self):
        self._by_name = []
        self._by_area = []

    def add(self, name, area):
        idx = bisect_left(self._by_name, name)
        self._by_name.insert(idx, name)
        self._by_area.insert(idx, area)

    def find_by_name(self, target):
        pos = bisect_left(self._by_name, target)
        if pos < len(self._by_name) and self._by_name[pos] == target:
            return pos
        return -1

    def find_by_area_range(self, min_area, max_area):
        lo = bisect_left(self._by_area, min_area)
        hi = bisect_right(self._by_area, max_area)
        return list(range(lo, hi))

    def get_area_by_name(self, target):
        pos = self.find_by_name(target)
        return self._by_area[pos] if pos >= 0 else None

def build_area_index(records):
    index = SoilAreaIndex()
    for record in records:
        index.add(record["name"], record["area"])
    return index

def query_area_by_name(index, name):
    return index.get_area_by_name(name)

def query_area_by_range(index, min_area, max_area):
    return [index._by_area[i] for i in index.find_by_area_range(min_area, max_area)]
