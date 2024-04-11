from typing import List
from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from . models import Episode, Season, Character, Award

def index(request):
    return render(request, 'pages/index.html')

class EpisodeList(ListView):
    model = Episode
    template_name = 'pages/episodes.html'
    context_object_name = 'Episode_list'

class SeasonList(ListView):
    model = Season
    template_name = 'pages/seasons.html'
    context_object_name = 'Season_list'

class CharacterList(ListView):
    model = Character
    template_name = 'pages/character.html'
    context_object_name = 'Character_list'  

class AwardList(ListView):
    model = Award
    tamplate_name= 'pages/award.html'
    context_object_name = 'Award_list'

