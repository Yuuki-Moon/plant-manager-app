from sqlmodel import Session, select

from database import engine
from models.breeder import Breeder


def get_all_breeders() -> list[Breeder]:
    with Session(engine) as session:
        return session.exec(select(Breeder).order_by(Breeder.name)).all()


def create_breeder(name: str, country: str, website: str) -> Breeder:
    breeder = Breeder(name=name, country=country, website=website)
    with Session(engine) as session:
        session.add(breeder)
        session.commit()
        session.refresh(breeder)
    return breeder

def delete_breeders(ids: list[int]) -> None:
    with Session(engine) as session:
        for breeder in session.exec(select(Breeder).where(Breeder.id.in_(ids))):
            session.delete(breeder)
        session.commit()

def update_breeder(breeder_id: int, name: str, country: str, website: str) -> None:
    with Session(engine) as session:
        breeder = session.get(Breeder, breeder_id)
        breeder.name, breeder.country, breeder.website = name, country, website
        session.add(breeder)
        session.commit()

def duplicate_breeder(breeder_id: int) -> None:
    with Session(engine) as session:
        original = session.get(Breeder, breeder_id)
        session.add(Breeder(name=f"{original.name} (copy)", country=original.country, website=original.website))
        session.commit()