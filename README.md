# 🎬 Movie Recommendation System

A content-based movie recommendation system built using Python and machine learning. This project recommends similar movies based on their genres, keywords, cast, crew, and plot overviews.

## 🌐 Live Demo

Try the deployed application:

[Movie Recommendation System](https://samit-movie-recommender.streamlit.app/)

## 📌 Overview

This project uses content-based filtering to recommend movies with similar characteristics. Movie metadata is processed and converted into numerical vectors using `CountVectorizer`. Cosine similarity is then used to identify movies with similar content.

## ✨ Features

- Content-based movie recommendations
- Movie similarity calculation using CountVectorizer and cosine similarity
- Movie selection through an interactive Streamlit interface
- Movie posters and information retrieved using the TMDB API
- Precomputed similarity matrix for faster recommendations

## 🛠️ Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- NLTK
- Streamlit
- TMDB API
- Git and GitHub
- Git LFS

## ⚙️ How It Works

1. **Data Collection:** Uses the TMDB 5000 Movies and Credits datasets.
2. **Data Preprocessing:** Cleans the data and extracts relevant information, including genres, keywords, cast, crew, and overviews.
3. **Feature Engineering:** Combines the extracted information into a single tags column.
4. **Vectorization:** Converts movie tags into numerical vectors using CountVectorizer.
5. **Similarity Calculation:** Uses cosine similarity to measure similarity between movies.
6. **Recommendation:** Returns the five most similar movies based on the selected movie.
7. **Deployment:** The application is deployed using Streamlit Community Cloud.

## 📂 Project Structure

```text
movie_recommendation_system/
│
├── artifacts/
│   ├── movie_list.pkl
│   └── similarity.pkl
│
├── data/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── src/
├── app.py
├── movie_recommendation.ipynb
├── requirements.txt
├── setup.py
├── .gitignore
├── .gitattributes
└── README.md
```

## 📊 Dataset

This project uses the TMDB 5000 Movies and Credits datasets.

The original datasets are not included in this repository.

## 🚀 Deployment

The application is deployed on Streamlit Community Cloud and is publicly accessible through the live demo link.

Git LFS is used to manage the large precomputed similarity matrix.

## 🔐 API Configuration

The application uses the TMDB API to retrieve movie information and posters.

The API key is stored securely using Streamlit Secrets and is not hardcoded in the source code.

## ⚠️ Disclaimer

This product uses the TMDB API but is not endorsed or certified by TMDB.

## 👨‍💻 Author

**Samit Shah**

GitHub: [wwwshahsamit123-cmyk](https://github.com/wwwshahsamit123-cmyk)

LinkedIn: [Samit Shah](https://www.linkedin.com/in/samit-shah-a98996412/)

## 📚 Project Status

Completed as a personal learning and portfolio project.