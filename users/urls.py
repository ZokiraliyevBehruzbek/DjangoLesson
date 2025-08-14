from django.urls import path

from users.views import register, generate_words, get_weather_by_country

urlpatterns = [
    path("register/", register, name="hello_world"),
    path("words/", generate_words, name="generate words"),
    path("weather/", get_weather_by_country, name="weather info")
]
