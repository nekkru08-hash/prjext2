from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.name}'


class Movie(models.Model):
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    title =  models.CharField(max_length=255)
    year = models.IntegerField()
    duration = models.PositiveIntegerField()
    rating = models.DecimalField(max_digits=10, decimal_places=2)
    is_showing = models.BooleanField(default=True)
    photo = models.ImageField(upload_to='movies/', blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2 , default=0)

    def __str__(self):
        return f'{self.title}--{self.year}--{self.duration}--{self.rating}--{self.is_showing}'
    