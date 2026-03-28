import streamlit as st
import random
from collections import Counter

st.set_page_config(page_title="Movie Recommendation System", layout="wide")

# CLASSES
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

    def avg_rating(self):
        return sum(self.ratings) / len(self.ratings) if self.ratings else 0


class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.history = []  # (movie, rating)

    def watch_movie(self, movie, rating):
        self.history.append((movie, rating))
        movie.add_view()
        movie.add_rating(rating)


# INITIAL DATA (SESSION STATE)
if "movies" not in st.session_state:
    st.session_state.movies = [
        Movie(1, "Avengers", "Action", 2012),
        Movie(2, "John Wick", "Action", 2014),
        Movie(3, "Titanic", "Romance", 1997),
        Movie(4, "Inception", "Sci-fi", 2010),
        Movie(5, "The Hangover", "Comedy", 2009),
        Movie(6, "Interstellar", "Sci-fi", 2014),
    ]

    # Generate Random Ratings & Views
    for m in st.session_state.movies:
        m.views = random.randint(10, 200)
        for _ in range(random.randint(3, 10)):
            m.add_rating(random.randint(2, 5))

if "users" not in st.session_state:
    st.session_state.users = {
        "101": User("101", "Adam"),
        "102": User("102", "Sarah"),
        "103": User("103", "John")
    }

# SIDEBAR USER SELECT
st.sidebar.title("Select User")
user_id = st.sidebar.selectbox("User ID", list(st.session_state.users.keys()))
user = st.session_state.users[user_id]

st.title("Movie Recommendation System")


# DISPLAY MOVIES
st.subheader("Movie List")

for m in st.session_state.movies:
    st.write(f"{m.title}, {m.genre}, {m.year}, {m.avg_rating():.1f}, {m.views}")


# RATE MOVIE
st.subheader("Rate a Movie")

movie_titles = [m.title for m in st.session_state.movies]
selected_movie_title = st.selectbox("Select Movie", movie_titles)
rating = st.slider("Rating", 1, 5)

if st.button("Submit Rating"):
    for m in st.session_state.movies:
        if m.title == selected_movie_title:
            user.watch_movie(m, rating)
            st.success("Rating submitted!")
            break


# RECOMMENDATION
st.subheader("🤖 Recommended Movies")

def recommend(user, movies):
    if not user.history:
        return sorted(movies, key=lambda m: m.avg_rating(), reverse=True)[:3]

    genres = [m.genre for m, _ in user.history]
    fav_genre = Counter(genres).most_common(1)[0][0]

    filtered = [m for m in movies if m.genre == fav_genre]
    return sorted(filtered, key=lambda m: m.avg_rating(), reverse=True)[:3]

recs = recommend(user, st.session_state.movies)

for m in recs:
    st.write(f"{m.title}, {m.genre}, {m.avg_rating():.1f}")


# SEARCH
st.subheader("🔍 Search Movies")

search_text = st.text_input("Search by title")
genre_filter = st.selectbox("Filter by genre", ["All"] + list(set(m.genre for m in st.session_state.movies)))

results = st.session_state.movies

if search_text:
    results = [m for m in results if search_text.lower() in m.title.lower()]

if genre_filter != "All":
    results = [m for m in results if m.genre == genre_filter]

for m in results:
    st.write(f"{m.title}, {m.genre}, {m.year}, {m.avg_rating():.1f}")


# ANALYTICS
st.subheader("Analytics")

# Most popular genre
all_genres = [m.genre for m in st.session_state.movies for _ in range(m.views)]
if all_genres:
    popular_genre = Counter(all_genres).most_common(1)[0][0]
    st.write(f"Most Popular Genre: {popular_genre}")

# Trending movies
st.write("Top Trending Movies:")
trending = sorted(
    st.session_state.movies,
    key=lambda m: (m.views * 0.7 + m.avg_rating() * 20),
    reverse=True
)[:3]

for m in trending:
    st.write(f"{m.title}, Views: {m.views}, {m.avg_rating():.1f}")

# USER HISTORY
st.subheader("User Watch History")

for m, r in user.history:
    st.write(f"{m.title} | Rating: {r}")


# ADMIN PANEL
st.subheader("Admin Panel")

with st.expander("Add Movie"):
    new_id = st.number_input("Movie ID", step=1)
    new_title = st.text_input("Title")
    new_genre = st.text_input("Genre")
    new_year = st.number_input("Year", step=1)

    if st.button("Add Movie"):
        st.session_state.movies.append(Movie(new_id, new_title, new_genre, new_year))
        st.success("Movie Added")
