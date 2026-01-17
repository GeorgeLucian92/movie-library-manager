from src.library import Library


def print_menu() -> None:
    print("\n=== Movie Library Manager ===")
    print("1. Add movie")
    print("2. View all movies")
    print("3. Search by genre")
    print("4. Delete movie (by title)")
    print("5. Exit")


def print_movies(movies) -> None:
    if not movies:
        print("\nNo movies found.")
        return

    print("\n--- Movies ---")
    for idx, m in enumerate(movies, start=1):
        print(f"{idx}. {m.title} ({m.year}) | {m.genre} | {m.imdb_url}")


def main() -> None:
    lib = Library()

    while True:
        print_menu()
        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            print("\nAdd a movie")
            title = input("Title: ")
            genre = input("Genre: ")
            year = input("Release year: ")
            imdb_url = input("IMDB URL: ")

            ok = lib.add_movie(title=title, genre=genre, year_str=year, imdb_url=imdb_url)
            if ok:
                print("\n✅ Movie added successfully.")
            else:
                print("\n❌ Invalid input. Make sure Title/Genre/IMDB URL are not empty and year is valid.")

        elif choice == "2":
            movies = lib.get_all()
            print_movies(movies)

        elif choice == "3":
            genre = input("\nGenre to search: ")
            results = lib.search_by_genre(genre)
            print_movies(results)

        elif choice == "4":
            title = input("\nTitle to delete: ")
            deleted = lib.delete_by_title(title)
            if deleted > 0:
                print(f"\n🗑️ Deleted {deleted} movie(s).")
            else:
                print("\nNothing deleted (title not found).")

        elif choice == "5":
            print("\nGoodbye! 👋")
            break

        else:
            print("\n❌ Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
