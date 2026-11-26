from app.api.schema.movie import Movie, MovieData, MovieMatch
from pathlib import Path
import json

from app.service.embedding_service import EmbeddingService

MOVIES_JSON = Path(__file__).parent.parent.parent / "movies.json"
EMBEDDINGS_JSON = Path(__file__).parent.parent.parent / "embeddings.json"


class MovieService:
    def __init__(
        self,
        embedding_service: EmbeddingService,
        movie_embeddings: list[MovieData] | None = None,
    ):
        self.embedding_service = embedding_service
        self.movie_embeddings = movie_embeddings or []

    async def get_movie_data(self) -> list[Movie]:
        movies_list = []
        with open(MOVIES_JSON, "r") as f:
            movies_dict = json.load(f)
            for movie in movies_dict:
                movies_list.append(
                    Movie(title=movie["title"], description=movie["description"])
                )
        return movies_list

    async def generate_movie_embeddings(self):
        movies_list = await self.get_movie_data()
        movie_match_list = await self.embedding_service.embed_movies(
            movies_data=movies_list
        )
        movies_match_dict_list = [
            movie_match.model_dump(mode="json") for movie_match in movie_match_list
        ]
        with open(EMBEDDINGS_JSON, "w") as f:
            json.dump(obj=movies_match_dict_list, fp=f, indent=4)

    async def get_movie_embeddings(self) -> list[MovieData] | None:
        with open(EMBEDDINGS_JSON, "r") as f:
            movie_match_dict_list = json.load(fp=f)
            movie_match_list = [
                MovieData(
                    title=movie_dict["title"],
                    description=movie_dict["description"],
                    embedding=movie_dict["embedding"],
                )
                for movie_dict in movie_match_dict_list
            ]
            return movie_match_list
        return None

    async def get_similar_movies(self, query: str, top_k: int = 3):
        embedding = await self.embedding_service.embed_query(query)
        if not self.movie_embeddings:
            raise Exception("Embeddings for movies not found!")
        movie_match_list = []
        for movie_data in self.movie_embeddings:
            if query.lower() == movie_data.title.lower():
                continue
            similarity_score = await self.embedding_service.cosine_similarity(
                embedding, movie_data.embedding
            )
            movie_match_list.append(
                MovieMatch(
                    title=movie_data.title,
                    description=movie_data.description,
                    embedding=movie_data.embedding,
                    similarity=similarity_score,
                )
            )
        movie_match_list.sort(key=lambda m: m.similarity, reverse=True)
        result = []
        for i in range(top_k):
            result.append(movie_match_list[i])

        return [Movie(title=res.title, description=res.description) for res in result]
