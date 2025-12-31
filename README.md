# Projet CRUD Django - Gestion d'Articles

Ce projet est une application Django complète avec des fonctionnalités CRUD (Create, Read, Update, Delete) pour gérer des articles.

## 📋 Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

## 🚀 Installation

### Étape 1 : Installer Django

```bash
pip install -r requirements.txt
```

Ou directement :
```bash
pip install Django
```

### Étape 2 : Créer et appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Étape 3 : Créer un superutilisateur (optionnel, pour l'admin Django)

```bash
python manage.py createsuperuser
```

### Étape 4 : Lancer le serveur de développement

```bash
python manage.py runserver
```

Le serveur sera accessible à l'adresse : http://127.0.0.1:8000/

## 📁 Structure du projet

```
DJANGO/
├── crud_project/          # Configuration du projet Django
│   ├── settings.py        # Paramètres du projet
│   ├── urls.py           # URLs principales
│   └── ...
├── articles/              # Application CRUD
│   ├── models.py         # Modèle Article
│   ├── views.py          # Vues CRUD
│   ├── forms.py          # Formulaires
│   ├── urls.py           # URLs de l'application
│   └── templates/        # Templates HTML
│       └── articles/
│           ├── base.html
│           ├── liste.html
│           ├── detail.html
│           ├── formulaire.html
│           └── supprimer.html
├── manage.py             # Script de gestion Django
└── requirements.txt      # Dépendances Python
```

## 🎯 Fonctionnalités

- ✅ **Create (Créer)** : Créer de nouveaux articles
- ✅ **Read (Lire)** : Voir la liste et les détails des articles
- ✅ **Update (Modifier)** : Modifier des articles existants
- ✅ **Delete (Supprimer)** : Supprimer des articles

## 🔗 URLs disponibles

- `/` - Liste de tous les articles
- `/article/<id>/` - Détails d'un article
- `/article/nouveau/` - Créer un nouvel article
- `/article/<id>/modifier/` - Modifier un article
- `/article/<id>/supprimer/` - Supprimer un article
- `/admin/` - Interface d'administration Django

## 📝 Modèle Article

Le modèle Article contient :
- `titre` : Titre de l'article
- `contenu` : Contenu de l'article
- `auteur` : Nom de l'auteur
- `date_creation` : Date de création (automatique)
- `date_modification` : Date de modification (automatique)
- `publie` : Statut de publication (booléen)

## 🎨 Interface

L'interface utilise Bootstrap 5 pour un design moderne et responsive.

## 📚 Ressources

- [Documentation Django](https://docs.djangoproject.com/)
- [Tutoriel Django](https://docs.djangoproject.com/en/4.2/intro/tutorial01/)

