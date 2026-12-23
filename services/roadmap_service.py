from datetime import timedelta

from repositories.points_repository import PointsRepository


class RoadMapService:
    def __init__(self):
        self.points_repo = PointsRepository()

    def create_roadmap(self, status: str, arrival_date):
        tags = []
        if "участник" in status.lower():
            tags.append("участник")
        if "член семьи" in status.lower() or "член_семьи" in status.lower():
            tags.append("член_семьи")
        if not tags:
            tags = ["участник"]

        points = self.points_repo.get_by_tags(tags)
        if not points:
            raise ValueError("Нет подходящих пунктов для выбранного статуса")

        elements = []
        for p in points:
            deadline = arrival_date + timedelta(days=p["days"])
            elements.append(
                {"content": p["content"], "deadline": deadline, "days": p["days"]}
            )
        return elements
