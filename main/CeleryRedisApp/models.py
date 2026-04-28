from django.db import models

## MODELS FOR SELECT RELATED, PRE_FETCH RELATED

class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Course(models.Model):
    name = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE,  related_name='course')

    def __str__(self):
        return self.name
    
