from operator import mod
from pyexpat import model
from re import template
from typing import List
from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from . models import Episode, Season, Character, Award, ShowAwards
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404

def index(request):
    return render(request, 'pages/index.html')

class EpisodeList(ListView):
    model = Episode
    template_name = 'pages/episodes.html'
    context_object_name = 'Episode_list'

class EpisodeDetail(DetailView):
    model = Episode
    template_name = 'pages/episode_details.html'
    pic = 'pic'
    context_object_name = 'episode'

    def get_object(self):
        overall = self.kwargs.get('overall')
        return get_object_or_404(Episode, overall=overall)

#-------------------------------------------

class SeasonList(ListView):
    model = Season
    template_name = 'pages/seasons.html'
    context_object_name = 'Season_list'



#-------------------------------------------
class CharacterList(ListView):
    model = Character
    template_name = 'pages/character.html'
    context_object_name = 'Character_list'  

class CharacterDetail(DeleteView):
    model = Character
    template_name = 'pages/character_details.html'
    context_object_name = 'character'

    def get_object(self):
        overall = self.kwargs.get('overall')
        return get_object_or_404(Character, overall=overall)


#-------------------------------------------

class AwardList(ListView):
    model = Award
    tamplate_name= 'pages/award.html'
    context_object_name = 'Award_list'

class ShowAward(ListView):
    model = ShowAwards
    template_name = 'pages/show_awards.html'
    context_object_name = 'Show_award'