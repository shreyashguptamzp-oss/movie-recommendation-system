import pandas as pd
import streamlit as st
import pickle

def recommend(movie):
    index = movies[movies['original_title'] == movie].index[0]

    movie_list = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movie_list:
        movie_id=i[0]
        #fetch posture
        
        recommended_movies.append(
            movies.iloc[i[0]].original_title
        )

    return recommended_movies


movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies['original_title'].values
)
st.button("Reset", type="primary")
if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)

    for movie in recommendations:
        st.write(movie)