import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


class PointsRepository:
    def __init__(self):
        self.path = DATA_DIR / "points.json"

    def get_all(self):
        with open(self.path, encoding="utf-8") as f:
            return json.load(f)

    def get_by_tags(self, tags: list[str]):
        all_points = self.get_all()
        result = []
        for p in all_points:
            if any(tag in p.get("tags", []) for tag in tags):
                result.append(p)
        return result
