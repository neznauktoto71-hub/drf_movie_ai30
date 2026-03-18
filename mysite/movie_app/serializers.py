from rest_framework import serializers

from .models import (UserProfile, Country, Director, Actor, Genre,
                     Movie, MovieLanguage, MovieMoments, Review, Favorite)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class MovieListSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True)
    genre = GenreSerializer(many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id', 'status', 'movie_name', 'movie_image', 'get_avg_rating', 'get_count_rating',
                  'release_date', 'country', 'genre']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating

    def get_count_rating(self, obj):
        return obj.get_count_rating



class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id', 'language_name', 'movie_video']

class MovieMomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = ['id', 'movie_moments']

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()

    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'



class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True)
    director = DirectorSerializer(many=True)
    genre = GenreSerializer(many=True)
    actor = ActorSerializer(many=True)
    movie_language = MovieLanguageSerializer(read_only=True, many=True)
    moments = MovieMomentsSerializer(read_only=True, many=True)
    reviews = ReviewSerializer(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['id', 'status', 'movie_name', 'movie_image', 'movie_trailer', 'get_avg_rating',
                  'get_count_rating', 'release_date', 'country', 'director', 'genre',
                  'type_quality', 'time_movie', 'actor', 'description',
                  'movie_language', 'moments', 'reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating

    def get_count_rating(self, obj):
        return obj.get_count_rating




