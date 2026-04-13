#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

# CHANGE DIRECTORY TO WHERE manage.py LIVES
cd src/ 

python manage.py collectstatic --no-input
python manage.py migrate