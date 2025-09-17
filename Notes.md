# Dev notes
python -m venv .venvs/coffee_shop
source .venvs/coffee_shop/bin/activate
pip freeze
./manage.py makemigrations
./manage.py migrate
pip list --not-required --format=freeze > requirements-dev.txt

# class notes
blank and nullable fields
Django field types
pillow - Validaciones en imágenes https://pillow.readthedocs.io/en/stable
Formularios
form_valid
reverse_lazy
crsr & cross side scripting

# Forms Crispy
{{ form|crispy }} # Renders form fields using tailwind styles (Predefined)
% crispy form  form.helper %} # Renders Form with fields and apply helper


# Admin Models
TabularInline
