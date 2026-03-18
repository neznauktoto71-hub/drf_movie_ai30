from django.contrib import admin
from .models import (UserProfile, Country, Genre, Director,
                     Actor, Movie, MovieLanguage, MovieMoments, Review, Favorite)

class MovieLanguageInLine(admin.TabularInline):
    model = MovieLanguage
    extra = 1

class MovieMomentsInLine(admin.TabularInline):
    model = MovieMoments
    extra = 1

class MovieAdmin(admin.ModelAdmin):
    inlines = [MovieLanguageInLine, MovieMomentsInLine]

admin.site.register(UserProfile)
admin.site.register(Country)
admin.site.register(Genre)
admin.site.register(Director)
admin.site.register(Actor)
admin.site.register(Movie, MovieAdmin)
admin.site.register(Review)
admin.site.register(Favorite)

