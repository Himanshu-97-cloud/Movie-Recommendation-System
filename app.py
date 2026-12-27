from fastapi import FastAPI
from pydantic import BaseModel
from main import recommend

app = FastAPI()

class Movie(BaseModel):
    movieName: str

@app.get('/')
def home():
    return {'message' : "hello world"}

@app.post('/movie_recommend')
def movie_recommend(movie : Movie):
    name = movie.movieName

    data = recommend(name)
    return {
        'message' : "Got the message perfectly",
        'Recomment Movies' : data
    }