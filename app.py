import pickle
import streamlit as st
import requests

def fetch_poster(movie_id):
    url =



def recommend(movie):
    index = movies[movies['title']== movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True , key= lambda x: x[1])
    recommended_movies_name = []
    recommended_movies_posters = []
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies_name.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies_name,recommended_movies_posters



st.header('MOVIES RECOMMENDATION SYSTEM')
movies = pickle.load(open('artifacts/movie_list.pkl','rb'))
similarity = pickle.load(open('artifacts/similarity.pkl','rb'))
movie_list = movies['title'].values
selected_movie = st.selectbox('Type or select a movie from the dropdown', movie_list)

if st.button('Show Recommendation'):

