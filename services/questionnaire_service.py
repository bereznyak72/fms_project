from dataclasses import dataclass
from datetime import date

from services.roadmap_service import RoadMapService


@dataclass
class RoadmapResult:
    destination: str
    text: str


class QuestionnaireService:

    def __init__(self):
        self.service = RoadMapService()

    def create_result(self, tags, arrival):
        if not tags:
            return RoadmapResult(
                destination="recommendation",
                text=(
                    "Вы не являетесь участником никакой программы.\n\n"
                    "Рекомендуем обратиться в ближайшее "
                    "управление МВД для уточнения возможности "
                    "участия в государственных программах.\n\n"
                    "Специалисты смогут проконсультировать вас "
                    "по необходимым документам и дальнейшим действиям."
                )
            )
        elements = self.service.create_roadmap(tags, arrival)

        today = date.today()
        text = "Дорожная карта сформирована:\n\n"
        overdue_count = 0

        for i, el in enumerate(elements, 1):
            status_mark = ""

            if el["deadline"] < today:
                status_mark = "  ⚠️ ПРОСРОЧЕНО"
                overdue_count += 1

            elif el["deadline"] == today:
                status_mark = "  ⚠️ Срок сегодня"

            text += f"{i}. {el['content']}\n"
            text += (
                f"   Срок: до "
                f"{el['deadline'].strftime('%d.%m.%Y')}"
                f"{status_mark}\n\n"
            )

        if overdue_count:
            text += (
                f"\nВнимание: {overdue_count} "
                f"пункт(ов) просрочено."
            )
        return RoadmapResult(
            destination="roadmap",
            text=text
        )