from django.shortcuts import render
import requests

API_KEY = "bfd5447a6d035161fa69aa2ac404110f"


# 🏠 HOME PAGE
def home(request):
    query = request.GET.get('q')

    try:
        if query:
            url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={query}"
        else:
            url = f"https://api.themoviedb.org/3/trending/movie/day?api_key={API_KEY}"

        data = requests.get(url).json()

        # 🔥 Hero slider ke liye top 5
        hero_movies = data.get('results', [])[:5]

        # 🎬 Grid ke liye 12 movies
        movies = data.get('results', [])[:12]

    except:
        hero_movies = []
        movies = []

    context = {
        'movies': movies,
        'hero_movies': hero_movies,
        'query': query
    }

    return render(request, 'home.html', context)


# 🎬 MOVIE DETAIL PAGE
def movie_detail(request, id):

    try:
        # 🎬 Movie Details
        url = f"https://api.themoviedb.org/3/movie/{id}?api_key={API_KEY}"
        data = requests.get(url).json()

        # 🎯 Similar Movies
        sim_url = f"https://api.themoviedb.org/3/movie/{id}/similar?api_key={API_KEY}"
        sim_data = requests.get(sim_url).json()

        similar_movies = sim_data.get('results', [])[:12]

    except:
        data = {}
        similar_movies = []

    context = {
        'movie': data,
        'similar_movies': similar_movies
    }

    return render(request, 'detail.html', context)