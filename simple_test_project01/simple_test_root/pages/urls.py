from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('episodes/', views.EpisodeList.as_view(), name='Episode_list'),
    path('seasons/', views.SeasonList.as_view(), name='Season_list'),
    path('characters/', views.CharacterList.as_view(), name='Character_list'),
    path('award/', views.AwardList.as_view(), name='Award_list'),
]