# Coffee Shop

Sistema de gestión para una cafetería desarrollado con Django que permite administrar productos, usuarios y pedidos.

## Características

- **Gestión de Productos**: Crear, listar y administrar productos del menú con imágenes
- **Sistema de Usuarios**: Autenticación y gestión de usuarios
- **Gestión de Pedidos**: Crear y administrar pedidos con productos
- **API REST**: Endpoints para integración con aplicaciones externas
- **Interfaz Moderna**: Diseño responsivo con Tailwind CSS

## Tecnologías

- **Backend**: Django 5.2.6
- **Base de Datos**: SQLite
- **Frontend**: HTML, Tailwind CSS
- **API**: Django REST Framework
- **Formularios**: Django Crispy Forms con Tailwind

## Estructura del Proyecto

```
coffee_shop/
├── coffee_shop/          # Configuración principal del proyecto
├── products/             # Aplicación de productos
├── users/                # Aplicación de usuarios
├── orders/               # Aplicación de pedidos
├── templates/            # Plantillas HTML
├── logos/                # Imágenes de productos
└── manage.py            # Script de administración de Django
```

## Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd coffee_shop
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Windows: .venv\Scripts\activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar base de datos**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Crear superusuario (opcional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Ejecutar servidor de desarrollo**
   ```bash
   python manage.py runserver
   ```

El servidor estará disponible en `http://127.0.0.1:8000/`

## Uso

### Acceso a la Aplicación

- **Página Principal**: `http://127.0.0.1:8000/` (redirige a la lista de productos)
- **Administración**: `http://127.0.0.1:8000/admin/`
- **API de Productos**: `http://127.0.0.1:8000/products/api/`

### Funcionalidades Principales

1. **Productos** (`/products/`)
   - Ver lista de productos disponibles
   - Crear nuevos productos
   - Acceder a la API REST

2. **Usuarios** (`/users/`)
   - Registro e inicio de sesión
   - Gestión de perfiles

3. **Pedidos** (`/orders/`)
   - Crear y gestionar pedidos
   - Asociar productos a pedidos

## API REST

El proyecto incluye una API REST para productos:

- **GET** `/products/api/` - Lista todos los productos
- **POST** `/products/api/` - Crear un nuevo producto (requiere autenticación)

### Ejemplo de Uso de la API

```bash
# Obtener lista de productos
curl http://127.0.0.1:8000/products/api/

# Crear un producto (requiere autenticación)
curl -X POST http://127.0.0.1:8000/products/api/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Café Americano", "description": "Café negro tradicional", "price": "2.50"}'
```

## Modelos de Datos

### Product
- `name`: Nombre del producto
- `description`: Descripción del producto
- `price`: Precio (DecimalField)
- `available`: Disponibilidad (BooleanField)
- `photo`: Imagen del producto (ImageField)
- `created_at`: Fecha de creación

### Order
- `user`: Usuario que realiza el pedido
- `is_active`: Estado del pedido
- `order_date`: Fecha del pedido

### OrderProduct
- `order`: Pedido asociado
- `product`: Producto del pedido
- `quantity`: Cantidad del producto

## Configuración

### Variables de Entorno

Para producción, configura las siguientes variables:

- `SECRET_KEY`: Clave secreta de Django
- `DEBUG`: Modo debug (False para producción)
- `ALLOWED_HOSTS`: Hosts permitidos
- `DATABASE_URL`: URL de la base de datos

### Configuración de Base de Datos

El proyecto está configurado para usar SQLite por defecto. Para cambiar a PostgreSQL o MySQL, modifica la configuración en `coffee_shop/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'tu_base_de_datos',
        'USER': 'tu_usuario',
        'PASSWORD': 'tu_contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Desarrollo

### Estructura de Aplicaciones

Cada aplicación Django sigue la estructura estándar:

- `models.py`: Definición de modelos
- `views.py`: Lógica de vistas
- `urls.py`: Configuración de URLs
- `forms.py`: Formularios
- `admin.py`: Configuración del panel de administración

### Comandos Útiles

```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Ejecutar tests
python manage.py test

# Recopilar archivos estáticos
python manage.py collectstatic
```

## Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Contacto

Para preguntas o sugerencias, puedes contactarme a mi LinkedIn en mi perfil