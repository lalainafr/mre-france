from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=140)
    date = models.DateTimeField()
    location = models.CharField(max_length=160, blank=True)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return self.title

class Sermon(models.Model):
    title = models.CharField(max_length=160)
    speaker = models.CharField(max_length=120, blank=True)
    preached_on = models.DateField()
    video_url = models.URLField(blank=True)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-preached_on"]

    def __str__(self):
        return self.title
