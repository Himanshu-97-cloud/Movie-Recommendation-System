# 🎬 CineMatch | Movie Recommendation System

CineMatch is a content-based movie recommendation system built with **Python, Streamlit, and FastAPI**. Select a movie to discover five similar movies based on their content.

## ✨ Features

- Select a movie from a searchable dropdown.
- Get **5 similar movie recommendations**.
- Simple, dark-themed Streamlit interface.
- FastAPI backend for handling recommendation requests.

## 🛠️ Tech Stack

- **Python**, **Pandas**, **NumPy**
- **Scikit-learn**: CountVectorizer and cosine similarity
- **FastAPI**: Backend API
- **Streamlit**: User interface
- **TMDB 5000 Movies Dataset**

## ⚙️ How It Works

1. Load and merge the movie and credits datasets.
2. Extract genres, keywords, top three cast members, director, and overview.
3. Combine these details into a single `tags` column.
4. Convert tags into vectors using **CountVectorizer**.
5. Calculate movie similarity using **cosine similarity**.
6. Return the top five most similar movies.

## 🚀 Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/Himanshu-97-cloud/Movie-Recommendation-System
cd <your-project-folder>
```

**2. Install dependencies**

```bash
pip install pandas numpy scikit-learn fastapi uvicorn streamlit requests
```

**3. Add the dataset files**

Place these files inside the `datasets/` folder:

```text
datasets/
├── tmdb_5000_movies.csv
└── tmdb_5000_credits.csv
```

**4. Start the FastAPI backend**

```bash
uvicorn api:app --reload
```

Replace `api` with your FastAPI file name (without `.py`) if different.

**5. Start the Streamlit app in another terminal**

```bash
streamlit run app.py
```

Replace `app.py` with your Streamlit file name if different.

Open the Streamlit URL shown in your terminal, select a movie, and click **Get Recommendations**.

## 📁 Project Structure

```text
project/
├── datasets/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── main.py          # Data processing and recommendation logic
├── api.py           # FastAPI backend (example filename)
├── app.py           # Streamlit interface (example filename)
└── README.md
```
## 👨‍💻 Author

**Himanshu Pal**

---

⭐ If you find this project useful, consider starring the repository!
