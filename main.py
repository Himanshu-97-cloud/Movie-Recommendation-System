import pandas as pd
import numpy as np
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ========== Importing and Merging Both files ==========
movies = pd.read_csv('./datasets/tmdb_5000_movies.csv')
credits = pd.read_csv('./datasets/tmdb_5000_credits.csv')

new_movies = movies[['genres', 'keywords', 'overview', 'title']]
new_credits = credits[['title', 'crew', 'cast']]

df = pd.merge(new_movies, new_credits, on='title', how='inner')

# ========== Cleaning the columns ==========

df['genres'] =  df['genres'].map(lambda x : ast.literal_eval(x))
df['genres'] = df['genres'].map(lambda x : [i['name'] for i in x])

df['keywords'] =  df['keywords'].map(lambda x : ast.literal_eval(x))
df['keywords'] = df['keywords'].map(lambda x : [i['name'] for i in x])

df['cast'] = df['cast'].map(lambda x : ast.literal_eval(x))
df['cast'] = df['cast'].map(lambda x : [i['name'] for i in x][:3])

df['crew'] = df['crew'].map(lambda x : ast.literal_eval(x))

df['title'] = df['title'].map(lambda x : x.lower())

def extractDirector(x):
    for i in x:
        if i['job'] == 'Director':
            return i['name']
    return None

df['crew'] = df['crew'].map(extractDirector)

# ========== Combining the columns ==========

df['genres'] = df['genres'].map(lambda x : [i.replace(" ", "") for i in x])
df['keywords'] = df['keywords'].map(lambda x : [i.replace(" ", "") for i in x])
df['cast'] = df['cast'].map(lambda x : [i.replace(" ", "") for i in x])
df['crew'] = df['crew'].str.replace(" ", "",).map(lambda x : [x])
df['overview'] = df['overview'].map(lambda x : [x])

df['tags'] = df['overview'] + df['genres'] + df['keywords'] + df['cast'] + df['crew']

df['tags'] = df['tags'].map(
    lambda x: " ".join(i for i in x if isinstance(i, str))
    if isinstance(x, list) else x
)

new_df = df[['title', 'tags']]

# ========== Vectorization and Cosine Similarity ==========

cv = CountVectorizer(max_features=5000, stop_words='english')
vectorizer = cv.fit_transform(df['tags'])

similarity = cosine_similarity(vectorizer)

# ========== Recommend Movie Main Function ==========

def recommend(movieName):
    movieIndex = int(new_df[new_df['title'] == movieName.lower()].index[0])
    result = [i[0] for i in sorted(enumerate(similarity[movieIndex]), reverse=True, key=lambda x : x[1])[1:6]]
    for i in new_df:
        return [new_df.iloc[j].title for j in result]

# ========== Trial Test ==========

# movie = 'Avatar'
# res = recommend(movie)
# print(res)

# ========== Movies List for Dropdown ==========

moviesSorted = sorted(new_df['title'])
movieList = list(map(lambda x : x.title(), moviesSorted))