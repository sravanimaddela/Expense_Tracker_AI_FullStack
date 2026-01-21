from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    description=models.CharField(max_length=255)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    date=models.DateField()
    category=models.CharField(max_length=50,blank=True)
    predicted_category=models.CharField(max_length=50,blank=True)

    def __str__(self):
        return f"{self.description}-{self.amount}"
