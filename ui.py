import streamlit as st
import requests
from main import movieList

# Page configuration
st.set_page_config(
    page_title="CineMatch | Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #090909, #181818);
        color: white;
    }

    .main-title {
        font-size: 55px;
        font-weight: 800;
        text-align: center;
        color: #E50914;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 19px;
        color: #AAAAAA;
        margin-bottom: 40px;
    }

    .movie-card {
        background: linear-gradient(145deg, #252525, #151515);
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #383838;
        text-align: center;
        margin-bottom: 15px;
        min-height: 110px;
    }

    .movie-name {
        font-size: 19px;
        font-weight: 600;
        color: #FFFFFF;
    }

    div.stButton > button {
        background: #E50914;
        color: white;
        border-radius: 10px;
        border: none;
        font-weight: 700;
        padding: 12px 25px;
        width: 100%;
    }

    div.stButton > button:hover {
        background: #B20710;
        color: white;
    }

    .stTextInput input {
        background-color: #242424;
        color: white;
        border-radius: 10px;
        padding: 15px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🎬 CineMatch</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover your next favorite movie with AI-powered recommendations</div>',
    unsafe_allow_html=True
)

st.divider()

# Search section
left, center, right = st.columns([1, 2, 1])

with center:

    st.subheader("🍿 Find Similar Movies")

    # title = st.text_input(
    #     "Movie Name",
    #     placeholder="e.g. Avatar, Inception, Interstellar..."
    # )

    title = st.selectbox(
        'Movie Name',
        options=movieList,
        placeholder="e.g. Avatar, Inception, Interstellar...",
        index=None
    )

    search = st.button(
        "🎥 Get Recommendations",
        type="primary"
    )

# API URL
URL = "http://127.0.0.1:8000/movie_recommend"

# Recommendation section
if search:

    if not title.strip():
        st.warning("⚠️ Please enter a movie name.")

    else:
        with st.spinner("🎬 Finding the perfect movies for you..."):

            try:
                response = requests.post(
                    url=URL,
                    json={"movieName": title.strip()},
                    timeout=30
                )

                if response.status_code == 200:

                    data = response.json()

                    movies = data.get("Recomment Movies", [])

                    if movies:

                        st.divider()

                        st.markdown("## 🍿 Recommended Movies")

                        st.success(
                            f"Found {len(movies)} recommendations for '{title}'"
                        )

                        # Display movies in cards
                        columns = st.columns(3)

                        for index, movie in enumerate(movies):

                            with columns[index % 3]:

                                st.markdown(
                                    f"""
                                    <div class="movie-card">
                                        <div style="font-size:30px;">🎞️</div>
                                        <div class="movie-name">{movie}</div>
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                    else:
                        st.info("No recommendations found for this movie.")

                else:
                    st.error(
                        f"API Error ({response.status_code}): {response.text}"
                    )

            except requests.exceptions.ConnectionError:
                st.error(
                    "❌ Cannot connect to FastAPI. Make sure your backend is running."
                )

            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out. Please try again.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# Footer
st.divider()

st.markdown(
    """
    <p style="text-align:center;color:#777;font-size:13px;">
        🎬 CineMatch | Movie Recommendation System
        <br>
        Built with ❤️ using Python, Streamlit & FastAPI
    </p>
    """,
    unsafe_allow_html=True
)