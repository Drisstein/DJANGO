# 📖 Guide Étape par Étape - Projet CRUD Django

## 🎯 Vue d'ensemble

Ce guide vous accompagne pour créer et utiliser votre projet CRUD Django de gestion d'articles.

---

## 📋 ÉTAPE 1 : Installation de Django

### 1.1 Vérifier Python
Ouvrez PowerShell ou CMD et vérifiez que Python est installé :
```bash
python --version
```

### 1.2 Installer Django
Installez Django via pip :
```bash
pip install -r requirements.txt
```

Ou directement :
```bash
pip install Django
```

### 1.3 Vérifier l'installation
```bash
python -m django --version
```

---

## 📋 ÉTAPE 2 : Configuration de la base de données

### 2.1 Créer les migrations
Les migrations transforment vos modèles Python en tables de base de données :
```bash
python manage.py makemigrations
```

Vous devriez voir :
```
Migrations for 'articles':
  articles\migrations\0001_initial.py
    - Create model Article
```

### 2.2 Appliquer les migrations
Créez les tables dans la base de données :
```bash
python manage.py migrate
```

Vous devriez voir plusieurs migrations appliquées, y compris celle de votre modèle Article.

---

## 📋 ÉTAPE 3 : Créer un superutilisateur (Optionnel)

Pour accéder à l'interface d'administration Django :
```bash
python manage.py createsuperuser
```

Suivez les instructions pour créer un nom d'utilisateur, email et mot de passe.

---

## 📋 ÉTAPE 4 : Lancer le serveur

### 4.1 Démarrer le serveur de développement
```bash
python manage.py runserver
```

### 4.2 Accéder à l'application
Ouvrez votre navigateur et allez à :
- **Application CRUD** : http://127.0.0.1:8000/
- **Admin Django** : http://127.0.0.1:8000/admin/

---

## 📋 ÉTAPE 5 : Utiliser l'application CRUD

### 5.1 Créer un article (CREATE)
1. Cliquez sur "Nouvel Article" dans la barre de navigation
2. Remplissez le formulaire :
   - **Titre** : Le titre de votre article
   - **Auteur** : Votre nom
   - **Contenu** : Le texte de l'article
   - **Publié** : Cochez si l'article doit être publié
3. Cliquez sur "Enregistrer"

### 5.2 Voir les articles (READ)
- La page d'accueil affiche tous les articles
- Cliquez sur "Voir" pour voir les détails d'un article

### 5.3 Modifier un article (UPDATE)
1. Depuis la liste ou la page de détail, cliquez sur "Modifier"
2. Modifiez les champs souhaités
3. Cliquez sur "Enregistrer"

### 5.4 Supprimer un article (DELETE)
1. Cliquez sur "Supprimer" depuis la liste ou la page de détail
2. Confirmez la suppression

---

## 🏗️ Structure du Projet

```
DJANGO/
│
├── crud_project/              # Configuration principale
│   ├── __init__.py
│   ├── settings.py            # ⚙️ Paramètres (base de données, apps, etc.)
│   ├── urls.py                # 🔗 URLs principales
│   ├── wsgi.py                # Serveur WSGI
│   └── asgi.py                # Serveur ASGI
│
├── articles/                  # Application CRUD
│   ├── __init__.py
│   ├── models.py              # 📊 Modèle Article (structure de données)
│   ├── views.py               # 🎯 Vues CRUD (logique métier)
│   ├── forms.py               # 📝 Formulaires
│   ├── urls.py                # 🔗 URLs de l'application
│   ├── admin.py               # 👤 Configuration admin Django
│   ├── apps.py                # ⚙️ Configuration de l'app
│   │
│   └── templates/             # 🎨 Templates HTML
│       └── articles/
│           ├── base.html      # Template de base
│           ├── liste.html     # Liste des articles
│           ├── detail.html    # Détails d'un article
│           ├── formulaire.html # Formulaire création/modification
│           └── supprimer.html # Confirmation suppression
│
├── manage.py                  # 🛠️ Script de gestion Django
├── requirements.txt           # 📦 Dépendances Python
├── README.md                  # 📖 Documentation
└── GUIDE.md                   # 📖 Ce guide
```

---

## 🔍 Explication des Fichiers Clés

### `models.py` - Le Modèle
Définit la structure de vos données (Article avec titre, contenu, auteur, etc.)

### `views.py` - Les Vues
Contient la logique de chaque page :
- `liste_articles()` : Affiche tous les articles
- `detail_article()` : Affiche un article spécifique
- `creer_article()` : Crée un nouvel article
- `modifier_article()` : Modifie un article existant
- `supprimer_article()` : Supprime un article

### `urls.py` - Les URLs
Mappe les URLs aux vues :
- `/` → Liste des articles
- `/article/1/` → Détails de l'article #1
- `/article/nouveau/` → Créer un article
- etc.

### `forms.py` - Les Formulaires
Définit les formulaires pour créer/modifier des articles avec validation.

### `templates/` - Les Templates
Fichiers HTML qui affichent l'interface utilisateur.

---

## 🐛 Résolution de Problèmes

### Erreur : "No module named django"
**Solution** : Installez Django avec `pip install Django`

### Erreur : "No such table: articles_article"
**Solution** : Exécutez les migrations :
```bash
python manage.py makemigrations
python manage.py migrate
```

### Erreur : "TemplateDoesNotExist"
**Solution** : Vérifiez que le dossier `templates/articles/` existe et contient les fichiers HTML.

### Le serveur ne démarre pas
**Solution** : Vérifiez qu'aucun autre processus n'utilise le port 8000, ou utilisez :
```bash
python manage.py runserver 8080
```

---

## 🎓 Prochaines Étapes

1. **Personnaliser le modèle** : Ajoutez des champs (image, catégorie, tags, etc.)
2. **Améliorer l'interface** : Ajoutez du CSS personnalisé
3. **Ajouter l'authentification** : Limitez la création/modification aux utilisateurs connectés
4. **Ajouter la pagination** : Pour gérer de nombreux articles
5. **Ajouter la recherche** : Permettez de rechercher des articles
6. **Ajouter les commentaires** : Créez un modèle Commentaire lié à Article

---

## 📚 Ressources Utiles

- [Documentation Django officielle](https://docs.djangoproject.com/)
- [Tutoriel Django pour débutants](https://docs.djangoproject.com/en/4.2/intro/tutorial01/)
- [Documentation des modèles Django](https://docs.djangoproject.com/en/4.2/topics/db/models/)

---

## ✅ Checklist de Démarrage

- [ ] Django installé
- [ ] Migrations créées (`makemigrations`)
- [ ] Migrations appliquées (`migrate`)
- [ ] Serveur lancé (`runserver`)
- [ ] Application accessible sur http://127.0.0.1:8000/
- [ ] Premier article créé
- [ ] Article modifié
- [ ] Article supprimé

**Félicitations ! Vous avez créé votre premier projet CRUD Django ! 🎉**

