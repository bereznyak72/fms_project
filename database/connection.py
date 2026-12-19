from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("fms.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("fms")

DATABASE_URL = "sqlite:///fms.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


def get_session():
    return SessionLocal()


def init_db():
    from models.entities import Base
    Base.metadata.create_all(bind=engine)
    logger.info("База данных инициализирована (SQLite)")
