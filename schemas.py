
from enum import Enum
from pydantic import BaseModel
from datetime import date

class GenreURLChoices(Enum):
    ROCK = "rock"
    POP = "pop"
    GRUNGE = "grunge"
    ELECTRONIC = "electronic"


class Album(BaseModel):
    title: str
    release_date: date

class BandBase(BaseModel):

    name: str
    genre: str
    albums: list[Album] = []

class BandCreate(BandBase):
    pass

class BandWithID(BandBase):
    id: int
