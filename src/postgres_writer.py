import time
import logging
from sqlalchemy import create_engine, Column, Integer, String, DateTime, func
from sqlalchemy.orm import declarative_base, sessionmaker

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
LOGGER = logging.getLogger(__name__)

Base = declarative_base()


class Deployment(Base):
    __tablename__ = "deployments"

    id = Column(Integer, primary_key=True)
    db_name = Column(String, nullable=False)
    status = Column(String, nullable=False)
    username = Column(String, nullable=False)
    creation_time = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)


def get_db_engine():
    return create_engine("postgresql://postgres:postgres@localhost:5432/mongo_metadata")


engine = get_db_engine()
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)


def write_deployment(db_name: str, status: str, username: str):
    while True:
        try:
            c = engine.connect()
            c.close()
            break
        except Exception as e:
            LOGGER.warning(f"++++ Retrying connection to the database because of: {e} ++++")
            time.sleep(1)

    with Session() as session:
        row = Deployment(db_name=db_name, status=status, username=username)
        session.add(row)
        session.commit()
        session.refresh(row)

    LOGGER.info(f"Inserted deployment id={row.id}")
    return row.id


def get_deployment_by_id(deployment_id: int):
    with Session() as session:
        return session.get(Deployment, deployment_id)
