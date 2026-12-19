from datetime import timedelta, date
from models.entities import Questionnaire, ForeignCitizen, RoadMap, RoadMapElement
from repositories.repositories import QuestionnaireRepository, PointsRepository, RoadMapRepository
import logging

logger = logging.getLogger("fms.service")


class QuestionnaireService:
    def __init__(self):
        self.repo = QuestionnaireRepository()

    def submit(self, status: str, arrival_date) -> Questionnaire:
        if not status or not status.strip():
            raise ValueError("Необходимо выбрать статус")
        if not arrival_date:
            raise ValueError("Необходимо указать дату прибытия")
        if arrival_date.year < 2000 or arrival_date.year > 2100:
            raise ValueError("Укажите корректный год (2000–2100)")
        try:
            citizen = ForeignCitizen(name="Иностранный гражданин", is_program_member=True)
            q = Questionnaire(citizen=citizen, status=status.strip(), arrival_date=arrival_date)
            result = self.repo.save(q)
            logger.info(f"Анкета создана: статус={status}, дата={arrival_date}")
            return result
        except ValueError:
            raise
        except Exception as e:
            logger.error(f"Ошибка сохранения анкеты: {e}")
            raise RuntimeError(f"Ошибка сохранения анкеты: {e}") from e

    def get_last(self) -> Questionnaire:
        try:
            return self.repo.get_last()
        except Exception as e:
            logger.error(f"Ошибка получения анкеты: {e}")
            raise RuntimeError(f"Ошибка получения анкеты: {e}") from e


class RoadMapService:
    def __init__(self):
        self.points_repo = PointsRepository()
        self.roadmap_repo = RoadMapRepository()
        self.q_service = QuestionnaireService()
        try:
            self.points_repo.init_default()
        except Exception as e:
            logger.error(f"Ошибка инициализации пунктов: {e}")
            raise RuntimeError(f"Ошибка инициализации пунктов: {e}") from e

    def create_for_last_questionnaire(self) -> RoadMap:
        try:
            q = self.q_service.get_last()
            if not q:
                raise ValueError("Сначала заполните анкету")
            if not q.arrival_date:
                raise ValueError("В анкете не указана дата прибытия")
            logger.info(f"Формирование дорожной карты для анкеты id={q.id}")
            return self.create_for_questionnaire(q)
        except ValueError:
            raise
        except Exception as e:
            logger.error(f"Ошибка формирования дорожной карты: {e}")
            raise RuntimeError(f"Ошибка формирования дорожной карты: {e}") from e

    def create_for_questionnaire(self, questionnaire: Questionnaire) -> RoadMap:
        try:
            points = self.points_repo.get_all()
            if not points:
                raise ValueError("В хранилище нет пунктов дорожной карты")
            roadmap = RoadMap(questionnaire_id=questionnaire.id)
            for p in points:
                if not p.days or p.days < 0:
                    continue
                deadline = questionnaire.arrival_date + timedelta(days=p.days)
                element = RoadMapElement(content=p.content or "Действие", deadline=deadline)
                roadmap.elements.append(element)
            if not roadmap.elements:
                raise ValueError("Не удалось создать элементы дорожной карты")
            result = self.roadmap_repo.save(roadmap)
            logger.info(f"Дорожная карта создана, элементов: {len(result.elements)}")
            return result
        except ValueError:
            raise
        except Exception as e:
            logger.error(f"Ошибка создания дорожной карты: {e}")
            raise RuntimeError(f"Ошибка создания дорожной карты: {e}") from e
