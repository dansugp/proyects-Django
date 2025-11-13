# 📚 Biblioteca

---

## 🚀 Cómo ejecutar el proyecto

1. Clona el repositorio:
```bash
git clone https://github.com/dansugp/proyects-Django.git
cd proyects-Django
 ```
Crea y activa un entorno virtual:

 ```bash
python -m venv env
env\Scripts\activate      # En Windows
# source env/bin/activate  # En Linux o Mac
 ```
Instala las dependencias:
 ```bash
pip install django
 ```
Aplica las migraciones:
 ```bash
python manage.py makemigrations
python manage.py migrate
 ```
Ejecuta el servidor:
 ```bash
python manage.py runserver
 ```
Carga los datos iniciales:
 ```bash
python manage.py shell
exec(open('biblioteca/poblar_datos.py', encoding='utf-8').read())
