# Blog Django - Application Security

## Auteur

**Matar Toure**

- 📧 Email : matartoure@protonmail.com
- 💼 LinkedIn : [in/matartoure](https://in/matartoure)
- 💻 GitHub : [98m16](https://github.com/98m16)

> Passionné par la cybersécurité avec **+5 ans d'expérience** en pentesting, SOC Engineering et SOC Analyst Level 1. Aujourd'hui spécialisé en **Sécurité des Applications**, j'aide les entreprises et startups à construire des forteresses digitales.

---

## Université

**Université Numérique Cheikh Hamidou Kane (UNCHK)**  
Master 2 MICDA - Langages et Frameworks Backend 2

---

## Projet

Blog de sécurité applicative développé avec Django 6.0.4.

---

## Installation

```bash
# 1. Créer l'environnement virtuel
python -m venv venv

# 2. Activer l'environnement
.\venv\Scripts\Activate.ps1

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Appliquer les migrations
python manage.py migrate

# 5. Créer un superutilisateur
python manage.py createsuperuser

# 6. Lancer le serveur
python manage.py runserver
```

---

## Structure du projet

```
Django/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── monblog/
│   ├── settings.py
│   └── urls.py
├── appsec_blog/
│   ├── models.py      
│   ├── views.py       
│   ├── admin.py       
│   └── urls.py        
├── templates/
│   └── appsec_blog/
│       ├── article_list.html
│       ├── article_detail.html
│       ├── article_form.html
│       └── article_confirm_delete.html
└── static/css/
    └── style.css
```

---

## Modèle Article

| Champ | Type | Description |
|-------|------|-------------|
| `id` | AutoField | Identifiant unique |
| `titre` | CharField(200) | Titre de l'article |
| `contenu` | TextField | Corps de l'article |
| `auteur` | CharField(100) | Nom de l'auteur |
| `image` | ImageField | Image de l'article |
| `date_publication` | DateTimeField | Date de publication |

---

## URLs

| URL | Vue | Description |
|-----|-----|-------------|
| `/` | ArticleListView | Liste des articles |
| `/article/<pk>/` | ArticleDetailView | Détail d'un article |
| `/article/create/` | ArticleCreateView | Créer un article |
| `/article/<pk>/edit/` | ArticleUpdateView | Modifier un article |
| `/article/<pk>/delete/` | ArticleDeleteView | Supprimer un article |

---

## Démarrage

```bash
.\venv\Scripts\Activate.ps1
python manage.py runserver 8080
```

- Blog : http://127.0.0.1:8080/
- Admin : http://127.0.0.1:8080/admin/

---

## Interface d'administration

L'interface admin permet de gérer les articles.

### URLs de l'admin

| Action | URL |
|--------|-----|
| Liste des articles | http://127.0.0.1:8080/admin/appsec_blog/article/ |
| Créer un article | http://127.0.0.1:8080/admin/appsec_blog/article/add/ |
| Modifier un article | http://127.0.0.1:8080/admin/appsec_blog/article/\<id\>/change/ |
| Supprimer un article | Sélectionner dans la liste → Actions → Supprimer |

### Identifiants admin

- Username : `admin`
- Password : `AppSec2026!`
