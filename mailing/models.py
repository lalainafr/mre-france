from django.db import models

class Message(models.Model):

    sujet = models.CharField(max_length=255)
    verset = models.TextField(null=True, blank=True)
    contenu = models.TextField()

    date_creation = models.DateTimeField(auto_now_add=True)

    nombre_destinataires = models.PositiveIntegerField(default=0)

    envoye = models.BooleanField(default=False)

    date_envoi = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.sujet

    class Meta:
        ordering = ['-date_creation']
        
        
        
    