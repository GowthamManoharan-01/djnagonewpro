from django.db import models

class Datas(models.Model):
    Name = models.CharField(max_length=20, default="")
    Age = models.IntegerField(default=0)
    Address = models.CharField(max_length=50, default="")
    Contact = models.CharField(max_length=15, default="")
    Mail = models.CharField(max_length=50, default="")

    def __str__(self):
        return self.Name
    