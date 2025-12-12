from django.db import models


class TestModel(models.Model):
    """A simple model for testing ContentType caching."""
    name = models.CharField(max_length=100)
    
    class Meta:
        app_label = 'testapp'
    
    def __str__(self):
        return self.name