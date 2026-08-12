from datetime import date

from pydantic import BaseModel

from .enums import GrowEnvironment, Stage


class Plant(BaseModel):
    id: int
    strain_id: int
    grow_environment: GrowEnvironment
    stage: Stage = Stage.SEEDLING
    seed_feminized: bool = True
    seed_auto: bool = False
    date_germination: date
    date_flowering_start: date | None = None
    date_harvest_expected: date | None = None
    date_harvest_actual: date | None = None
    pot_size_liters: float | None = None
    notes: str = ""