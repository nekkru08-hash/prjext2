from django.contrib import admin
from .models import Genre,Movie


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title','year','rating','price','is_showing','duration']
    list_filter = ['title','year','rating','price','is_showing','duration']
    search_fields = ['title','rating','price']




