import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie Dataset
movies = pd.DataFrame({
    'title': [
        'The Dark Knight',
        'Batman Begins',
        'The Batman',
        'Iron Man',
        'Avengers: Endgame',
        'Captain America: Civil War',
        'Spider-Man: No Way Home',
        'Doctor Strange',
        'Inception',
        'Interstellar',
        'The Prestige',
        'Titanic',
        'The Notebook',
        'La La Land',
        'Avatar',
        'Avatar: The Way of Water',
        'The Martian',
        'Gravity',
        'Joker',
        'Fight Club',
        'John Wick',
        'Mission Impossible',
        'Top Gun: Maverick',
        'The Conjuring',
        'Annabelle',
        'The Nun',
        'Frozen',
        'Moana',
        'Toy Story',
        'Finding Nemo'
    ],
    'genres': [
        'Action Crime Drama',
        'Action Adventure',
        'Action Crime Mystery',
        'Action SciFi Adventure',
        'Action SciFi Adventure',
        'Action Adventure SciFi',
        'Action Adventure Fantasy',
        'Fantasy Adventure SciFi',
        'SciFi Thriller Mystery',
        'SciFi Adventure Drama',
        'Mystery Thriller Drama',
        'Romance Drama',
        'Romance Drama',
        'Romance Musical Drama',
        'SciFi Adventure Fantasy',
        'SciFi Adventure Fantasy',
        'SciFi Adventure Drama',
        'SciFi Thriller Drama',
        'Crime Drama Thriller',
        'Drama Thriller',
        'Action Thriller Crime',
        'Action Spy Thriller',
        'Action Drama Adventure',
        'Horror Mystery Thriller',
        'Horror Supernatural Thriller',
        'Horror Mystery Supernatural',
        'Animation Family Fantasy',
        'Animation Adventure Family',
        'Animation Family Comedy',
        'Animation Adventure Family'
    ]
})

# Similarity Model
vectorizer = CountVectorizer()
genre_matrix = vectorizer.fit_transform(movies['genres'])
similarity = cosine_similarity(genre_matrix)

def recommend(movie_name, num_recommendations=5):
    index = movies[movies['title'] == movie_name].index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []

    for movie in scores[1:num_recommendations+1]:
        recommendations.append(movies.iloc[movie[0]]['title'])

    return recommendations


# UI
st.title("🎬 Movie Recommendation System")
st.write("Get movie recommendations based on your favorite movie!")

selected_movie = st.selectbox(
    "Choose a movie:",
    movies['title']
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")
    for movie in recommendations:
        st.write("✅", movie)