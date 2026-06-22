# 🎬 Movie Recommendation System

## Description

This project is a simple Movie Recommendation System developed using Python, Streamlit, Pandas, and Scikit-learn.

The system recommends movies to users based on their selected movie using **Content-Based Filtering**. Movie genres are converted into numerical vectors using **CountVectorizer**, and **Cosine Similarity** is used to find movies with similar genres.

The application provides recommendations through an interactive Streamlit web interface.

## Features

* User-friendly web interface using Streamlit
* Movie recommendations based on genre similarity
* Content-Based Filtering approach
* Cosine Similarity for recommendation generation
* Interactive movie selection dropdown
* Instant recommendations

## Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn
* CountVectorizer
* Cosine Similarity

## Dataset

The project contains a sample dataset of movies from different genres:

* Action
* Adventure
* Sci-Fi
* Romance
* Thriller
* Horror
* Animation
* Drama
* Mystery

## How It Works

1. The user selects a movie from the dropdown menu.
2. The system converts movie genres into numerical vectors.
3. Cosine Similarity is calculated between movies.
4. The top 5 most similar movies are recommended.

## Project Objective

To build a simple recommendation system that suggests movies to users based on their preferences using Content-Based Filtering techniques.

## How to Run

Install required libraries:

```bash
pip install streamlit pandas scikit-learn
```

Run the application:

```bash
streamlit run recommend.py
```

## Sample Output

Input:

* Interstellar

Recommended Movies:

* The Martian
* Gravity
* Avatar
* Avatar: The Way of Water
* Inception

## Future Improvements

* Add movie posters
* Use larger movie datasets
* Implement Collaborative Filtering
* Add movie ratings and reviews
* Deploy online using Streamlit Cloud

## Author

Pravallika
