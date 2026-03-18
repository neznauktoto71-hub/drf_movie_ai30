from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

STATUS_CHOICES = (
('pro', 'pro'),
('simple', 'simple')
)

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='+996')
    profile_image = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    status = models.CharField(max_length=7, choices=STATUS_CHOICES, default='simple')

class Country(models.Model):
    country_name = models.CharField(max_length=32, unique=True)

class Director(models.Model):
    director_name = models.CharField(max_length=32)
    bio = models.TextField(null=True, blank=True)
    director_image = models.ImageField(upload_to='director_images/')

    def __str__(self):
        return self.director_name

class Actor(models.Model):
    actor_name = models.CharField(max_length=32)
    actor_images = models.ImageField(upload_to='actor_images/')
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.actor_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.genre_name



class Movie(models.Model):
    movie_name = models.CharField(max_length=32)
    movie_image = models.ImageField(upload_to='movie_images/')
    movie_trailer = models.FileField(upload_to='movie_trailers/')
    country = models.ManyToManyField(Country)
    director = models.ManyToManyField(Director)
    actor = models.ManyToManyField(Actor)
    genre = models.ManyToManyField(Genre)
    TYPE_QUALITY = (
    ('1080', '1080'),
    ('720', '720'),
    ('480', '480')
    )
    type_quality = models.CharField(max_length=5, choices=TYPE_QUALITY)
    time_movie = models.PositiveSmallIntegerField(default=0)
    description = models.TextField(null=True, blank=True)
    release_date = models.DateField()
    created_at = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=7, choices=STATUS_CHOICES, default='simple')

    def __str__(self):
        return self.movie_name

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum([i.stars for i in reviews]) / reviews.count(), 2)
        return 0

    def get_count_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return reviews.count()
        return 0

class MovieLanguage(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_language')
    language_name = models.CharField(max_length=32)
    movie_video = models.FileField(upload_to='movie_videos/')

    def __str__(self):
        return f'{self.movie}: {self.language_name}'

class MovieMoments(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='moments')
    movie_moments = models.ImageField(upload_to='movie_moments/')

    def __str__(self):
        return f'{self.movie}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    comment = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)

    def __str__(self):
        return f'{self.movie}: {self.user} | {self.stars}'

class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.user}: {self.movie}'


