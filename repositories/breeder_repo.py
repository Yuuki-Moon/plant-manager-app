from sqlmodel import Session, select

from database import engine
from models.breeder import Breeder


def get_all_breeders() -> list[Breeder]:
    with Session(engine) as session:
        return session.exec(select(Breeder).order_by(Breeder.name)).all()


def create_breeder(name: str, country: str) -> Breeder:
    breeder = Breeder(name=name, country=country)
    with Session(engine) as session:
        session.add(breeder)
        session.commit()
        session.refresh(breeder)
    return breeder

