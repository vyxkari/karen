from django.db import models 

class Games(models.Model):
    title = models.CharField(max_length=200)            
    developers = models.CharField(max_length=200)         
    genre = models.CharField(max_length=100)             
    description = models.TextField()                     
    publish_date = models.DateField()                     
    created_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.title
