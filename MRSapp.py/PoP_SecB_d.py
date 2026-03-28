import streamlit as st
import random

st.title("Movie Recommendation Admin Dashboard")


# Movie Class
class Movie:
    def __init__(self, movie_id, title, genre, year):
        self.movie_id = movie_id
        self.title = title
        self.genre = genre
        self.year = year
        self.ratings = []
        self.views = 0

    def add_rating(self, rating):
        self.ratings.append(rating)

    def add_view(self):
        self.views += 1

    def get_avg(self):
        return sum(self.ratings) / len(self.ratings) if self.ratings else 0



# DATA
movies = [
    Movie(1, "Avengers", "Action", 2012),
    Movie(2, "John Wick", "Action", 2014),
    Movie(3, "Titanic", "Romance", 1997),
    Movie(4, "Inception", "Sci-fi", 2010),
    Movie(5, "The Hangover", "Comedy", 2009),
]


for m in movies:
    m.views = random.randint(20, 200)
    for _ in range(random.randint(5, 15)):
        m.add_rating(random.randint(2, 5))



# DISPLAY MOVIES
st.subheader("Movie List")

for m in movies:
    st.write(f"{m.title}, {m.genre}, {m.year}, {m.get_avg():.1f}, {m.views}")



# ADD MOVIE
st.subheader("Add Movie")

with st.form("add_movie"):
    movie_id = st.number_input("Movie ID", step=1)
    title = st.text_input("Title")
    genre = st.text_input("Genre")
    year = st.number_input("Year", step=1)

    submitted = st.form_submit_button("Add Movie")

    if submitted:
        movies.append(Movie(movie_id, title, genre, year))
        st.success("Movie added!")



# ANALYTICS
st.subheader("Analytics")

if st.button("Show Most Watched"):
    sorted_movies = sorted(movies, key=lambda x: x.views, reverse=True)
    for m in sorted_movies[:3]:
        st.write(f"{m.title} ({m.views} views)")

if st.button("Show Trending"):
    sorted_movies = sorted(
        movies,
        key=lambda m: (m.views * 0.7 + m.get_avg() * 20),
        reverse=True
    )
    for m in sorted_movies[:3]:
        st.write(f"{m.title}, {m.get_avg():.1f}")