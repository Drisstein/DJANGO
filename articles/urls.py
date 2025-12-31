from django.urls import path
from . import views

app_name = 'articles'

urlpatterns = [
    path('', views.liste_articles, name='liste_articles'),
    path('article/<int:pk>/', views.detail_article, name='detail_article'),
    path('article/nouveau/', views.creer_article, name='creer_article'),
    path('article/<int:pk>/modifier/', views.modifier_article, name='modifier_article'),
    path('article/<int:pk>/supprimer/', views.supprimer_article, name='supprimer_article'),
]

