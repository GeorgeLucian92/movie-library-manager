from datetime import datetime
from typing import List, Optional

from src.movie import Movie
from src.storage import Storage


class Library:
    def __init__(self, storage: Optional[Storage] = None) -> None:
        self.storage = storage or Storage()

    def get_all(self) -> List[Movie]:
        # mereu reîncarcă din fișier (ca să fie “current content”)
        return self.storage.load_movies()

    def add_movie(self, title: str, genre: str, year_str: str, imdb_url: str) -> bool:
        title = title.strip()
        genre = genre.strip()
        imdb_url = imdb_url.strip()

        if not title or not genre or not imdb_url:
            return False

        # Validare year
        try:
            year = int(year_str)
        except ValueError:
            return False

        current_year = datetime.now().year
        if year < 1888 or year > current_year:
            return False

        movies = self.storage.load_movies()
        movies.append(Movie(title=title, genre=genre, year=year, imdb_url=imdb_url))
        self.storage.save_movies(movies)
        return True

    def delete_by_title(self, title: str) -> int:
        title = title.strip().lower()
        movies = self.storage.load_movies()
        remaining = [m for m in movies if m.title.strip().lower() != title]
        deleted_count = len(movies) - len(remaining)
        if deleted_count > 0:
            self.storage.save_movies(remaining)
        return deleted_count

    def search_by_genre(self, genre: str) -> List[Movie]:
        genre = genre.strip().lower()
        movies = self.storage.load_movies()
        return [m for m in movies if m.genre.strip().lower() == genre]
