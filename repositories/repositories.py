from models.entities import Questionnaire, Point, RoadMap
from database.connection import get_session
from sqlalchemy.orm import joinedload
import logging

logger = logging.getLogger("fms.repo")


class QuestionnaireRepository:
    def save(self, questionnaire: Questionnaire) -> Questionnaire:
        session = get_session()
        try:
            session.add(questionnaire)
            session.commit()
            session.refresh(questionnaire)
            qid = questionnaire.id
            logger.info(f"Анкета сохранена, id={qid}")
            return self.get_by_id(qid)
        except Exception as e:
            session.rollback()
            logger.error(f"Ошибка сохранения анкеты: {e}")
            raise
        finally:
            session.close()

    def get_by_id(self, qid: int) -> Questionnaire:
        session = get_session()
        try:
            q = session.query(Questionnaire).options(joinedload(Questionnaire.citizen)).filter_by(id=qid).first()
            return q
        finally:
            session.close()

    def get_last(self) -> Questionnaire:
        session = get_session()
        try:
            q = session.query(Questionnaire).order_by(Questionnaire.id.desc()).first()
            return q
        finally:
            session.close()


class PointsRepository:
    def get_all(self):
        session = get_session()
        try:
            points = session.query(Point).all()
            return points
        finally:
            session.close()

    def init_default(self):
        session = get_session()
        try:
            if session.query(Point).count() == 0:
                session.add(Point(
                    content="Подготовить свидетельство участника программы, документы, удостоверяющие личность, и документы членов семьи.",
                    days=5
                ))
                session.add(Point(
                    content="Явиться в Управление по вопросам миграции МВД и пройти постановку на учёт участника и включенных в свидетельство членов семьи.",
                    days=10
                ))
                session.commit()
                logger.info("Пункты дорожной карты инициализированы")
        except Exception as e:
            session.rollback()
            logger.error(f"Ошибка инициализации пунктов: {e}")
            raise
        finally:
            session.close()


class RoadMapRepository:
    def save(self, roadmap: RoadMap) -> RoadMap:
        session = get_session()
        try:
            session.add(roadmap)
            session.commit()
            session.refresh(roadmap)
            rid = roadmap.id
            logger.info(f"Дорожная карта сохранена, id={rid}")
            return self.get_by_id(rid)
        except Exception as e:
            session.rollback()
            logger.error(f"Ошибка сохранения дорожной карты: {e}")
            raise
        finally:
            session.close()

    def get_by_id(self, rid: int) -> RoadMap:
        session = get_session()
        try:
            r = (
                session.query(RoadMap)
                .options(joinedload(RoadMap.elements))
                .filter_by(id=rid)
                .first()
            )
            return r
        finally:
            session.close()
