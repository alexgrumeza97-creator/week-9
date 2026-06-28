from django.db import models

class Event(models.Model):
    event_name = models.CharField(max_length=100)
    date = models.DateField()
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.event_name

