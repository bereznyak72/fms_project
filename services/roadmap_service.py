from datetime import timedelta

from repositories.points_repository import PointsRepository


class RoadMapService:
    def __init__(self):
        self.points_repo = PointsRepository()

    def create_roadmap(self, tags: list[str], arrival_date):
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
