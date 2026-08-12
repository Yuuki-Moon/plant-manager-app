from sqlmodel import Field, SQLModel


class Breeder(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    country: str = ""
    website: str = ""