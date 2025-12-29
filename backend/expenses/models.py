from django.db import models

# Create your models here.
class Expense(models.Model):
    amount = models.FloatField()
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    date = models.DateField()

    def __str__(self):
        return f"{self.category} - {self.amount}"
