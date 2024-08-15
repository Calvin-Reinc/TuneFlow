from django.shortcuts import render, get_object_or_404
from .models import Artist, Album, Track

# Create your views here.
# music/views.py


def index(request):
    """Display all songs"""
    albums = Album.objects.all()
    return render(request, 'index.html', {'albums': albums})

def album_detail(request, album_id):
    """Display details of a specific album"""
    album = get_object_or_404(Album, pk=album_id)
    return render(request, 'album_detail.html', {'album': album})

def artist_detail(request, artist_id):
    """Display details of a specific artist"""
    artist = get_object_or_404(Artist, pk=artist_id)
    return render(request, 'artist_detail.html', {'artist': artist})
