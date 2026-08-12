from pydantic import BaseModel


class SeedBank(BaseModel):
    id: int
    name: str
    website: str = ""
    country: str = ""
    notes: str = ""