import streamlit as st
import pickle
import pandas as pd
import requests

API_KEY = "fa2e33f47536408f964fcbffebd81214"


import requests


def fetch_poster(movie_id):

    try:

        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

        return None

    except Exception:
        return None

def recommend(movie):

    movie_index = movies[movies["title"] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].id

        recommended_movie_names.append(
            movies.iloc[i[0]].title
        )

        poster = fetch_poster(movie_id)

        recommended_movie_posters.append(poster)

    return recommended_movie_names, recommended_movie_posters


movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))

st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies["title"].values
)

if st.button("Recommend"):

    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):

        with cols[i]:

            st.write(names[i])

            if posters[i]:
                st.image(posters[i])