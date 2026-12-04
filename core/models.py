from django.db import models

# Create your models here.
class Workspace(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

from django.db import models

class Topic(models.Model):
    id = models.AutoField(primary_key=True)
    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name='topics'
    )

    name = models.CharField(max_length=255)
    slug = models.SlugField()
    order = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)
    # Markdown documentation
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order']
        unique_together = ('workspace', 'slug')

    def __str__(self):
        return f"{self.workspace.name} - {self.name}"