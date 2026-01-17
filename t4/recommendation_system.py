movies = {
    "Avengers": ["action", "superhero", "fantasy"],
    "Titanic": ["romance", "drama"],
    "Inception": ["sci-fi", "thriller"],
    "Joker": ["drama", "psychological"],
    "Interstellar": ["sci-fi", "space"],
    "Bahubali": ["action", "history", "fantasy"],
    "3 Idiots": ["comedy", "drama"],
    "KGF": ["action", "drama"],
    "Avatar": ["sci-fi", "fantasy"],
    "Notebook": ["romance", "drama"]
}

print("Available movies:")
for movie in movies:
    print("-", movie)

fav = input("\nEnter your favorite movie: ")

if fav not in movies:
    print("Movie not found in database")
else:
    user_genres = movies[fav]
    print("\nRecommended movies:")

    for movie in movies:
        if movie != fav:
            common = set(user_genres).intersection(movies[movie])
            if len(common) > 0:
                print(movie)
