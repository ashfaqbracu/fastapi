from fastapi import FastAPI, HTTPException
from schemas import GenreURLChoices, Band, Album
from datetime import date

app = FastAPI()





BANDS = [
    {'id': 1, 'name': 'The Beatles', 'genre': 'rock'},
    {'id': 2, 'name': 'Nirvana', 'genre': 'grunge'},
    {'id': 3, 'name': 'Daft Punk', 'genre': 'electronic', 'albums': [
        {'title': 'Discovery', 'release_date': date(2001, 3, 12)}
    ]},
    {'id': 4, 'name': 'Adele', 'genre': 'pop'},
]

@app.get("/")
async def index() -> dict[str, str]:
    return {"message": "Hello, World!"}

@app.get('/about')
async def about() -> str:
    return "This is the about page."



@app.get('/bands')
async def bands(genre: GenreURLChoices | None = None) -> list[Band]:
    if genre:
        return [
            Band(**b) for b in BANDS if b['genre'].lower() == genre.value.lower()
        ]
    return [
        Band(**b) for b in BANDS
    ]

@app.get('/bands/{band_id}')
async def get_band_by_id(band_id: int) -> Band:
    band_data = next((b for b in BANDS if b['id'] == band_id), None)
    if band_data:
        return Band(**band_data)
    else:
        raise HTTPException(status_code=404, detail="Band not found")
    

# @app.get('/bands/genre/{genre}')
# async def get_bands_by_genre(genre: GenreURLChoices) -> list[dict]:
#     return [band for band in BANDS if band['genre'].lower() == genre.value.lower()]

