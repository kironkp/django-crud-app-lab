from django.db import models
from django.urls import reverse


class Plant(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    age = models.IntegerField()

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('plant-detail', kwargs={'plant_id': self.id})


class Watering(models.Model):
    AMOUNTS = (
        ('S', 'A splash'),
        ('M', 'A normal pour'),
        ('L', 'A deep soak'),
    )

    date = models.DateField('Watering date')
    amount = models.CharField(max_length=1, choices=AMOUNTS, default=AMOUNTS[1][0])
    notes = models.TextField(max_length=250, blank=True)

    plant = models.ForeignKey(Plant, on_delete=models.CASCADE)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f'{self.get_amount_display()} on {self.date}'
