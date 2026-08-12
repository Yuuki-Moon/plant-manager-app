from enum import Enum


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