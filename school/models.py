from django.db import models

# Create your models here.
class Students(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(null=True, blank=True)
    group = models.CharField(max_length=50)
    is_activate = models.BooleanField(default=True)


    def str(self):
        return self.first_name

    class Meta:
        verbose_name = 'student'
        verbose_name_plural = 'students'