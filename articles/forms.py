from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):
    """Formulaire pour créer et modifier des articles"""
    
    class Meta:
        model = Article
        fields = ['titre', 'contenu', 'auteur', 'publie']
        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Entrez le titre de l\'article'
            }),
            'contenu': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Entrez le contenu de l\'article'
            }),
            'auteur': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Entrez le nom de l\'auteur'
            }),
            'publie': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'titre': 'Titre',
            'contenu': 'Contenu',
            'auteur': 'Auteur',
            'publie': 'Publié',
        }

