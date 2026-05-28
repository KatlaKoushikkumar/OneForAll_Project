from django.db import models
from accounts.models import User

class Document(models.Model):

    title = models.CharField(max_length=200)

    file = models.FileField(upload_to='documents/')

    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title