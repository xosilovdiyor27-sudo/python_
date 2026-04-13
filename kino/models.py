from django.db import models

class Kino(models.Model):
    nomi = models.CharField(max_length=200)
    tavsif = models.TextField()
    rasm = models.ImageField(upload_to='kino/')
    sana = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nomi


class Baho(models.Model):
    kino = models.ForeignKey(Kino, on_delete=models.CASCADE, related_name='baholar')
    qiymat = models.IntegerField()