from pydantic import BaseModel, Field


class Movie(BaseModel):
    title: str = Field(description="Title of the movie", min_length=2)
    description: str = Field(description="Description of the movie", min_length=10)


class MovieData(Movie):
    embedding: list[float] = Field(description="Vector embedding of description")

class MovieMatch(MovieData):
    similarity: float = Field(description="Similarity score with given query or movie")
    