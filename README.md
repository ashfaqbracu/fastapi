# FastAPI Music Bands API

A simple REST API built with FastAPI for managing music bands and their albums.

## Features

- 🎵 Get all bands or filter by genre
- 🔍 Search bands by ID
- 📀 Filter bands that have albums
- ⚡ Fast and async with FastAPI
- 📝 Automatic API documentation with Swagger UI
- 🎯 Type hints and Pydantic models for data validation

## API Endpoints

### Base Endpoints
- `GET /` - Welcome message
- `GET /about` - About page

### Bands Endpoints
- `GET /bands` - Get all bands
  - Query parameters:
    - `genre` (optional): Filter by genre (rock, pop, grunge, electronic)
    - `has_albums` (optional): Filter bands that have albums (true/false)
- `GET /bands/{band_id}` - Get a specific band by ID

## Data Models

### Band
- `id`: Unique identifier
- `name`: Band name
- `genre`: Music genre (rock, pop, grunge, electronic)
- `albums`: List of albums (optional)

### Album
- `title`: Album title
- `release_date`: Release date

## Sample Data

The API includes sample data for the following bands:
- The Beatles (Rock)
- Nirvana (Grunge)
- Daft Punk (Electronic) - includes "Discovery" album
- Adele (Pop)

## Installation & Setup

### Prerequisites
- Python 3.13+
- uv (recommended) or pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/ashfaqbracu/fastapi.git
cd fastapi
```

2. Install dependencies using uv:
```bash
uv sync
```

Or using pip:
```bash
pip install fastapi uvicorn[standard]
```

### Running the Application

1. Start the development server:
```bash
uvicorn main:app --reload
```

2. Open your browser and navigate to:
   - API: http://localhost:8000
   - Interactive API docs (Swagger UI): http://localhost:8000/docs
   - Alternative API docs (ReDoc): http://localhost:8000/redoc

## Usage Examples

### Get all bands
```bash
curl http://localhost:8000/bands
```

### Get bands by genre
```bash
curl http://localhost:8000/bands?genre=rock
```

### Get bands with albums
```bash
curl http://localhost:8000/bands?has_albums=true
```

### Get a specific band
```bash
curl http://localhost:8000/bands/1
```

## Project Structure

```
fastapi/
├── main.py          # Main FastAPI application
├── schemas.py       # Pydantic models and enums
├── pyproject.toml   # Project dependencies
├── uv.lock         # Lock file for dependencies
└── README.md       # This file
```

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running the application
- **Pydantic**: Data validation using Python type hints
- **Python 3.13**: Latest Python version

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

**Ashfaq** - [GitHub](https://github.com/ashfaqbracu)

---

⭐ Star this repository if you found it helpful!
