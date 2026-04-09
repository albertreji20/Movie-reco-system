import pandas as pd
import warnings
warnings.filterwarnings("ignore")

movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

data = pd.merge(ratings, movies, on='movieId')

matrix = data.pivot_table(index='userId', columns='title', values='rating')

# 🔍 Smart search function
def find_movie(name):
    name = name.lower()
    matches = [movie for movie in matrix.columns if name in movie.lower()]
    
    if not matches:
        return None
    
    return matches[0]  # best match


def recommend(movie_name):
    movie_ratings = matrix[movie_name]
    
    similar = matrix.corrwith(movie_ratings)
    similar = pd.DataFrame(similar, columns=['correlation'])
    similar.dropna(inplace=True)
    
    similar['num_ratings'] = data.groupby('title')['rating'].count()
    similar = similar[similar['num_ratings'] > 100]
    
    similar = similar[similar.index != movie_name]
    
    similar = similar.sort_values(by='correlation', ascending=False)
    
    return similar.head(10)


# 🎯 Main program
movie = input("Enter movie name: ")

matched_movie = find_movie(movie)

if matched_movie is None:
    print("❌ Movie not found.")
else:
    print(f"✅ Using: {matched_movie}")
    print(recommend(matched_movie))