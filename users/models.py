from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom user model that extends the default Django user model.
    You can add additional fields here if needed.
    """
    # Example of an additional field
    bio = models.TextField(blank=True, null=True)
    count = models.IntegerField(blank=True, null=True)
    word = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username

    class Meta:
        db_table = "users"        

# class Words(AbstractUser):

#     count = models.IntegerField(blank=True)
#     word = models.TextField(blank=True)

#     def __str__(self):
#         return super().__str__()
    
#     class Meta:
#         db_table = "words"