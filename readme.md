Local run (for dev):
flask run --host=0.0.0.0 --port=5000


Production run (Linux server with Gunicorn + Nginx):
gunicorn --workers 4 --bind 0.0.0.0:8000 wsgi:app
