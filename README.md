# Movie Recommendation API

A FastAPI service that recommends movies using semantic similarity over movie descriptions, powered by Google Generative AI embeddings (`langchain-google-genai`) and cosine similarity.

## Features

- **Semantic Search**: Find movies similar to a free-text query or a movie title.
- **Automatic Embedding Generation**: Generates `embeddings.json` from `movies.json` on startup if it does not already exist, and caches embeddings in memory via FastAPI `lifespan`.
- **Docker Ready**: Includes a non-root `Dockerfile` for containerized deployment.

## Project Structure

```text
.
├── app/
│   ├── api/
│   │   ├── dependencies.py      # FastAPI dependencies & cached embedding model
│   │   ├── routers.py           # API router aggregation
│   │   ├── schema/
│   │   │   └── movie.py         # Pydantic models (Movie, MovieData, MovieMatch)
│   │   └── v1/
│   │       └── search.py        # /search endpoints
│   ├── core/
│   │   └── config.py            # Environment settings (Pydantic BaseSettings)
│   ├── service/
│   │   ├── embedding_service.py # Embedding generation & cosine similarity
│   │   └── movie_service.py     # Movie data loading & similarity search
│   └── main.py                  # FastAPI app & lifespan initialization
├── movies.json                  # Source movie titles and descriptions
├── Dockerfile
└── pyproject.toml
```

## Prerequisites

- Python `>= 3.12.3`
- A Google Gemini API key

## Configuration

Create a `.env` file in the project root with the required environment variables:

```env
GOOGLE_API_KEY=your_google_api_key
GOOGLE_EMBEDDING_MODEL=models/gemini-embedding-001
```

## Running Locally

1. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -e .
   ```

   To include dev dependencies (`pytest`, `pytest-asyncio`, `httpx`, `ruff`, `mypy`):

   ```bash
   pip install -e ".[dev]"
   ```

3. **Start the server:**

   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

   Interactive API docs will be available at `http://localhost:8000/docs`.

## Running with Docker

Build and run the container (passing your `.env` file at runtime):

```bash
docker build -t movie-recommendation .
docker run -p 8000:8000 --env-file .env movie-recommendation
```

## API Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Health check returning server status |
| `GET` | `/search/movie/{movie_name}` | Returns the top 3 similar movies for a movie name |
| `GET` | `/search/query/{query}` | Returns the top 3 similar movies matching a text query |

### Example Request

```bash
curl "http://localhost:8000/search/query/space%20survival%20astronaut"
```

### Example Response

```json
[
  {
    "title": "Gravity",
    "description": "An astronaut stranded in space struggles to survive and return safely to Earth."
  },
  {
    "title": "The Martian",
    "description": "An astronaut stranded on Mars uses science and ingenuity to survive until rescue."
  },
  {
    "title": "Interstellar",
    "description": "A group of astronauts travel through a wormhole searching for a new home for humanity."
  }
]
```
