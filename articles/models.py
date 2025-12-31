from django.db import models


class Article(models.Model):
    """Modèle pour représenter un article"""
    titre = models.CharField(max_length=200, verbose_name="Titre")
    contenu = models.TextField(verbose_name="Contenu")
    auteur = models.CharField(max_length=100, verbose_name="Auteur")
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    date_modification = models.DateTimeField(auto_now=True, verbose_name="Date de modification")
    publie = models.BooleanField(default=False, verbose_name="Publié")

    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"
        ordering = ['-date_creation']

    def __str__(self):
        return self.titre

