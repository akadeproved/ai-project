MAIN=app.py
MEMORY=512
VERSION=recommended
DISPLAY_NAME=iapedro
DESCRIPTION=Chat com IA usando Groq + Flask
SUBDOMAIN=iapedro
AUTORESTART=true
START=python -m gunicorn --bind 0.0.0.0:80 app:app