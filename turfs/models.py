from django.db import models

class Turf(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    sport = models.CharField(max_length=50)
    price_per_hour = models.FloatField()
    image = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class Booking(models.Model):
    turf = models.ForeignKey(Turf, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.turf.name} - {self.date} {self.time}"