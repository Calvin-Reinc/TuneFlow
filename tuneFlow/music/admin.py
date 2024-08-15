from django.contrib import admin
from .models import Artist, Album, Track

# Register your models here.
class SongAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'album')


admin.site.register(Artist)
admin.site.register(Album)
admin.site.register(Track, SongAdmin)