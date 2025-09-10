from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Task(models.Model):
    title = models.CharField(max_length=200)
    endline_date = models.DateTimeField()  
    description = models.CharField(max_length=500)  
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    status = models.BooleanField(default=False)
    user=models.ForeignKey(User,on_delete=models.CASCADE)

    def _str_(self):
        return self.title


