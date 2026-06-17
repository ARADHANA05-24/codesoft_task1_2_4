import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Movie dataset

movies = {
    "Movie": [
        "Avengers",
        "Iron Man",
        "Titanic",
        "The Notebook",
        "Batman",
        "Spider Man",
        "Toy Story",
        "Finding Nemo",
        "Interstellar",
        "Inception"
    ],

    "Genre": [
        "action superhero",
        "action superhero",
        "romance drama",
        "romance drama",
        "action superhero",
        "action superhero",
        "animation family",
        "animation family",
        "science fiction",
        "science fiction"
    ]
}


df = pd.DataFrame(movies)


# Convert genres into numbers

vectorizer = TfidfVectorizer()

genre_matrix = vectorizer.fit_transform(df["Genre"])



# Similarity calculation

similarity = cosine_similarity(genre_matrix)



def recommend(movie_name):

    movie_name = movie_name.lower()


    if movie_name not in df["Movie"].str.lower().values:
        print("Movie not found")
        return



    index = df[df["Movie"].str.lower() == movie_name].index[0]


    scores = list(enumerate(similarity[index]))


    scores = sorted(
        scores,
        key=lambda x:x[1],
        reverse=True
    )


    print("\nRecommended Movies:")


    count = 0


    for i,score in scores:

        if df.iloc[i]["Movie"].lower() != movie_name:

            print("-", df.iloc[i]["Movie"])

            count += 1


        if count == 3:
            break




print("🎬 AI Movie Recommendation System")


while True:

    user = input(
        "\nEnter movie name (or exit): "
    )


    if user.lower()=="exit":
        print("Goodbye!")
        break


    recommend(user)