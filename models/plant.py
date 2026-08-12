from datetime import date
from enum import Enum

from pydantic import BaseModel



class Variety(Enum):
    INDICA = "indica"
    SATIVA = "sativa"
    HYBRID = "hybrid"


class GrowEnvironment(Enum):
    INDOOR = "indoor"
    OUTDOOR = "outdoor"
    GREENHOUSE = "greenhouse"


class Stage(Enum):
    SEEDLING = "seedling"
    VEGETATIVE = "vegetative"
    FLOWERING = "flowering"
    HARVESTED = "harvested"
    DRYING = "drying"
    CURING = "curing"


class PlantStrain(BaseModel):
    """Catalog info from the seedbank product page — shared by all your plants."""

    strain: str
    breeder: str
    seed_bank: str
    variety: Variety
    genetics: str
    flowering_weeks: str
    thc_percent: str
    cbd_percent: str


class Plant(BaseModel):
    """A single plant you're growing — references a strain, tracks its lifecycle."""

    id: str
    strain: PlantStrain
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