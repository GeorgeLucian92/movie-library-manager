import json
from pathlib import Path
from typing import List

from src.movie import Movie


class Storage:
    def __init__(self, file_path: str = "data/movies.json") -> None:
        self.file_path = Path(file_path)

        # Asigură existența folderului și a fișierului
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def load_movies(self) -> List[Movie]:
        try:
            raw = self.file_path.read_text(encoding="utf-8").strip()
            if not raw:
                return []

            data = json.loads(raw)
            if not isinstance(data, list):
                return []

            movies: List[Movie] = []
            for item in data:
                if not isinstance(item, dict):
                    continue
                try:
                    movies.append(Movie.from_dict(item))
                except (KeyError, ValueError, TypeError):
                    # dacă există o intrare coruptă, o ignorăm
                    continue
            return movies

        except (json.JSONDecodeError, OSError):
            return []

    def save_movies(self, movies: List[Movie]) -> None:
        payload = [m.to_dict() for m in movies]
        self.file_path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )
