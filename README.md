# Maison de Grâce — starter Django

Site vitrine responsive pour une église évangélique contemporaine.

## Démarrer en local

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# macOS/Linux : source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/

- Accueil : `/`
- Contact : `/contact/`
- Administration : `/admin/`

## Personnalisation à faire avant mise en ligne

1. Remplacer « Maison de Grâce » par le nom réel de l'église.
2. Modifier l'adresse, les horaires, l'e-mail et les textes dans `templates/`.
3. Remplacer les photos Unsplash dans `static/css/style.css` par les photos autorisées de votre église.
4. Renseigner les événements et prédications depuis l'administration Django.
5. Configurer `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, HTTPS et les paramètres e-mail en production.

Le formulaire de contact affiche une confirmation mais n'envoie pas encore d'e-mail : configurez un backend e-mail Django et `send_mail` avant la production.
# mre-france
