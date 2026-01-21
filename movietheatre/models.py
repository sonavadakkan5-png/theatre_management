from django.db import models

# Create your models here.

class Theatre(models.Model):

    title=models.CharField(max_length=200)

    language = models.CharField(max_length=200)

    CATEGORY_OPTIONS = (
        ("drama","drama"),
        ("action","action"),
        ("comedy","comedy"),
        ("other","other")
    )

    category = models.CharField(max_length=200,choices=CATEGORY_OPTIONS,default="other")

    duration = models.PositiveIntegerField()

    ticket_price=models.PositiveIntegerField()

    seat_capacity = models.PositiveIntegerField()

    location = models.CharField(max_length=200)

    def __str__(self):
        
        return self.title