from dataclasses import dataclass


@dataclass
class Movie:
    title: str
    genre: str
    year: int
    imdb_url: str

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "genre": self.genre,
            "year": self.year,
            "imdb_url": self.imdb_url,
        }

    @staticmethod
    def from_dict(data: dict) -> "Movie":
        return Movie(
            title=data["title"],
            genre=data["genre"],
            year=int(data["year"]),
            imdb_url=data["imdb_url"],
        )
