from django.shortcuts import render,redirect,get_object_or_404
from .models import Genre,Movie


def movie_list(request):
    movies = Movie.objects.all()
    return render(request,'list_movie.html', {'movies':movies})


def create_list(request):
    if request.method == 'POST':
        Movie.objects.create(
            genre_id = request.POST.get('genre'), 
            title = request.POST.get('title'),
            year = request.POST.get('year'),
            duration = request.POST.get('duration'),
            rating = request.POST.get('rating'),
            is_showing = request.POST.get('is_showing') =='on',
            price = request.POST.get('price'),
            photo = request.FILES.get('photo'),
        )
        return redirect('movie_list')
    genres = Genre.objects.all()
    return render (request,'list_create.html',{'genres':genres})


def update_movie(request,pk):
    movie = get_object_or_404(Movie,pk=pk)
    if request.method == 'POST':
        movie.genre_id = request.POST.get('genre')
        movie.title = request.POST.get('title')
        movie.year = request.POST.get('year')
        movie.duration = request.POST.get('duration')
        movie.rating = request.POST.get('rating')
        movie.is_showing = request.POST.get('is_showing') == 'on'
        movie.price = request.POST.get('price')
        if request.FILES.get('photo'):
            movie.photo = request.FILES.get('photo')
            movie.save()
        return redirect ('movie_list')
    genres = Genre.objects.all()
    return render(request,'list_update.html', {'movie':movie, 'genres':genres})


def delete_movie(request,pk):
    movie = get_object_or_404(Movie,pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')
    return render(request,'list_delete.html', {'movie':movie})