from django.urls import path
from . import views

urlpatterns = [
    path('',views.movie_list,name='movie_list'),
    path('create/',views.create_list,name='movie_create'),
    path('update/<int:pk>/',views.update_movie, name='movie_update'),
    path('delete/<int:pk>/',views.delete_movie, name='movie_delete')
]
