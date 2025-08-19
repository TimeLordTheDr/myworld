from django.db import models


class Member(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    salary = models.IntegerField(default=0)

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"
