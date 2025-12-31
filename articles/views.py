from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Article
from .forms import ArticleForm


def liste_articles(request):
    """Affiche la liste de tous les articles"""
    articles = Article.objects.all()
    return render(request, 'articles/liste.html', {'articles': articles})


def detail_article(request, pk):
    """Affiche les détails d'un article"""
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'articles/detail.html', {'article': article})


def creer_article(request):
    """Crée un nouvel article"""
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Article créé avec succès!')
            return redirect('liste_articles')
    else:
        form = ArticleForm()
    return render(request, 'articles/formulaire.html', {'form': form, 'titre_page': 'Créer un article'})


def modifier_article(request, pk):
    """Modifie un article existant"""
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, 'Article modifié avec succès!')
            return redirect('detail_article', pk=article.pk)
    else:
        form = ArticleForm(instance=article)
    return render(request, 'articles/formulaire.html', {'form': form, 'article': article, 'titre_page': 'Modifier l\'article'})


def supprimer_article(request, pk):
    """Supprime un article"""
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Article supprimé avec succès!')
        return redirect('liste_articles')
    return render(request, 'articles/supprimer.html', {'article': article})

