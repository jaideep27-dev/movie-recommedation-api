from langchain.embeddings import Embeddings

from app.api.schema.movie import Movie, MovieData
from math import sqrt


class EmbeddingService:
    def __init__(self, embedding_model: Embeddings):
        self.embedding_model = embedding_model

    async def embed_movies(self, movies_data: list[Movie]):
        movie_match_list = []
        for movie_data in movies_data:
            embedding = await self.embedding_model.aembed_query(movie_data.description)
            movie_match_list.append(
                MovieData(title=movie_data.title, description=movie_data.description, embedding=embedding)
            )
        return movie_match_list

    async def cosine_similarity(self, query: list[float], movie: list[float]) -> float:
        # dot product / magnitude of both
        dot_product = 0
        ss_of_query = 0
        ss_of_movie = 0
        for i in range(len(query)):
            dot_product += query[i] * movie[i]
            ss_of_query += query[i] * query[i]
            ss_of_movie += movie[i] * movie[i]

        return dot_product / (sqrt(ss_of_query) * sqrt(ss_of_movie))

    async def embed_query(self, query: str, top_k: int = 3):
        query_embedding = await self.embedding_model.aembed_query(query)
        return query_embedding
