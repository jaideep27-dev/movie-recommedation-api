from fastapi import FastAPI
from app.api.routers import routers
from contextlib import asynccontextmanager
from app.api.dependencies import get_embedding_model

from app.service.embedding_service import EmbeddingService
from app.service.movie_service import MovieService, EMBEDDINGS_JSON
import logging

logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    embedding_model = get_embedding_model()
    embedding_service = EmbeddingService(embedding_model=embedding_model)
    movie_service = MovieService(embedding_service=embedding_service)
    import os

    if os.path.exists(EMBEDDINGS_JSON) and os.path.getsize(EMBEDDINGS_JSON) > 0:
        logger.info("Embeddings are already generated")
    else:
        # Load once into memory for the lifetime of the app
        logger.info("Embeddings are not generated. Creating now...")
        await movie_service.generate_movie_embeddings()

    app.state.movie_embeddings = await movie_service.get_movie_embeddings()
    yield

    app.state.movie_embeddings = []


app = FastAPI(lifespan=lifespan)

app.include_router(routers)


@app.get("/")
async def root():
    return "Movie Recommendation server is running..."
