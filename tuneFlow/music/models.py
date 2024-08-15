from django.db import models

# Create your models here.
class Artist(models.Model):
    name = models.CharField(max_length=90, blank=False)
    bio  = models.TextField(blank=True, null=True) 
    pic  = models.ImageField(upload_to='media/artist_covers/', blank=True, null=True)
    def __str__(self):
        return self.name

class Album(models.Model):

    listOfAllGenres = {
        "1" : "Country",
        "2" : "Electronic music",
        "3" : "Jazz",
        "4" : "Hip hop",
        "5" : "Blues",
        "6" : "Classical music",
        "7" : "Rock",
        "10" : "Pop music",
        "12" : "Reggae",
        "13" : "Soul",
        "14" : "Pop",
        "15" : "Alternative"}

    title = models.CharField(max_length=200, blank=False)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='albums')
    cover_image = models.ImageField(upload_to='media/album_covers/', blank=True, null=True)
    release_date = models.DateField(auto_now=True)
    genre = models.CharField(max_length=100, choices=listOfAllGenres)
    def __str__(self):
        return self.title

class Track(models.Model):
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='songs')
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='songs', blank=True, null=True)
    file_path = models.FileField(upload_to='media/songs/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.artist.name}"

