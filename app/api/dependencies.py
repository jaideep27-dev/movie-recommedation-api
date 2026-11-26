from typing import Annotated

from fastapi import Depends, Request

from app.api.schema.movie import MovieData
from app.core.config import llm_settings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.embeddings import Embeddings

from app.service.embedding_service import EmbeddingService
from app.service.movie_service import MovieService
from functools import lru_cache

@lru_cache(maxsize=1)
def get_embedding_model():
    return GoogleGenerativeAIEmbeddings(
        model=llm_settings.GOOGLE_EMBEDDING_MODEL, api_key=llm_settings.GOOGLE_API_KEY
    )


EmbeddingModelDep = Annotated[Embeddings, Depends(get_embedding_model)]


def get_embedding_service(embedding_model: EmbeddingModelDep):
    return EmbeddingService(embedding_model=embedding_model)


EmbeddingServiceDep = Annotated[EmbeddingService, Depends(get_embedding_service)]


def get_movie_embeddings(request: Request) -> list[MovieData]:
    return request.app.state.movie_embeddings


def get_movie_service(
    embedding_service: EmbeddingServiceDep,
    movie_embeddings: Annotated[list[MovieData], Depends(get_movie_embeddings)],
):
    return MovieService(embedding_service=embedding_service, movie_embeddings=movie_embeddings)


MovieServiceDep = Annotated[MovieService, Depends(get_movie_service)]
