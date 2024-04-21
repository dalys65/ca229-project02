from django.contrib import admin
from .models import Episode, FanFavourite, Season, Character, Award, ShowAwards

admin.site.register(Episode)
admin.site.register(Season)
admin.site.register(Character)
admin.site.register(Award)
admin.site.register(ShowAwards)
admin.site.register(FanFavourite)
