
# Create your models here.


from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='movie_posters/')
    description = models.TextField()
    category = models.CharField(max_length=100)
    time = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    invented_date = models.DateField()

    def __str__(self):
        return self.name