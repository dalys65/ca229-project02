from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('episode/', views.EpisodeList.as_view(), name='Episode_list'),
    path('seasons/', views.SeasonList.as_view(), name='Season_list'),
    path('character/', views.CharacterList.as_view(), name='Character_list'),
    path('award/', views.AwardList.as_view(), name='Award_list'),
    path('showaward/', views.ShowAward.as_view(), name='Show_award'),
    path('episode/<int:overall>/', views.EpisodeDetail.as_view(), name='episodedetail'),
    path('character/<int:overall>/', views.CharacterDetail.as_view(), name='characterdetail'),
    path('favourites/', views.FavouritesList.as_view(), name='Favourites_list'),
    path('favourites/ep_create', views.AddEpisode.as_view(), name="addepisode"),
    path('favourites/delete/<int:num>', views.EpisodeDelete.as_view(), name='episodedelete'),
    path('contact/', views.contact, name='contact'),
]