from random import choices
from django.db import models
from django.urls import reverse

sn = [
   (1, 'Season 1'),
   (2, 'Season 2'),
   (3, 'Season 3'),
   (4, 'Season 4'),
   (5, 'Season 5'),

]

actor_awards = [
   (1, 'Golden Globe'),
   (2, 'Emmy'),
   (3, 'BAFTA'),
   (4, 'Satellite Awards'),
]

class Episode(models.Model):
    title = models.CharField(max_length=50)
    season = models.IntegerField(choices=sn)
    number = models.IntegerField(range(0, 20), default=0)
    rating = models.FloatField(null=True)
    directed_by = models.CharField(max_length=60)
    written_by = models.CharField(max_length=60)
    overall = models.IntegerField(default=0)


    def __str__(self):
        return self.title
        
    def get_absolute_url(self):
        return reverse('episodedetail', kwargs={'overall':self.overall})


class Season(models.Model):
    season = models.IntegerField(choices=sn)
    episode_amount = models.IntegerField(range(0, 20), default=0)
    release_year = models.IntegerField(default=0)

    def __str__(self):
        return str(self.season)


class Character(models.Model):
    name = models.CharField(max_length=50)
    played_by = models.CharField(max_length=50)
    pic = models.ImageField(default = 'placeholder.png', blank = True)
    overall = models.IntegerField(default=0)

    def __str__(self):
        return self.played_by

    def get_absolute_url(self):
        return reverse('characterdetail', kwargs={'overall':self.overall})
        
class Award(models.Model):
    actor = models.ForeignKey(Character, on_delete=models.CASCADE)
    award = models.IntegerField(choices=actor_awards)
    type = models.CharField(max_length=50, default='Unknown')
    year = models.CharField(max_length=4, default='Unknown')

    def __str__(self):
        return f'{self.actor} - {self.get_award_display()}'


class ShowAwards(models.Model):
    award = models.CharField(max_length=50, default='Unknown')
    type = models.CharField(max_length=50, default='Unknown')
    year = models.CharField(max_length=4, default='Unknown')

    def __str__(self):
        return self.award