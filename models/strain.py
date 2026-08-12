from pydantic import BaseModel

from .enums import Variety


class Strain(BaseModel):
    id: int
    name: str
    breeder_id: int
    seed_bank_id: int
    genetics: str = ""
    variety: Variety
    flowering_weeks: str = ""
    thc_percent: str = ""
    cbd_percent: str = ""
    notes: str = ""