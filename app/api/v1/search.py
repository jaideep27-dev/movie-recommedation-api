from fastapi import APIRouter

from app.api.dependencies import MovieServiceDep

router = APIRouter(prefix="/search", tags=["search"])


@router.get("/movie/{movie_name}")
async def search_movie(movie_name: str, movie_service: MovieServiceDep):
    return await movie_service.get_similar_movies(query=movie_name)


@router.get("/query/{query}")
async def search_query(query: str, movie_service: MovieServiceDep):
    return await movie_service.get_similar_movies(query=query)
