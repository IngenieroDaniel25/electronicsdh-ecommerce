# ElectronicsDH - Plataforma E-Commerce

Tienda web de comercio electrónico desarrollada con Python, Django y MySQL para gestionar el catálogo de productos tecnológicos, vista de detalle, carrito de compras persistente mediante sesiones (request.session) y confirmación de compra con descuento automático de inventario.

## Tecnologías utilizadas
- Backend: Python 3, Django
- Base de datos: MySQL
- Frontend: HTML5, CSS3
- Control de versiones y planificación: Git, GitHub, GitHub Projects

## Instalación y configuración
1. Clonar el repositorio:
   git clone https://github.com/IngenieroDaniel25/electronicsdh-ecommerce.git
   cd electronicsdh-ecommerce
2. Crear y activar el entorno virtual en PowerShell:
   python -m venv venv
   .\venv\Scripts\Activate.ps1
3. Instalar las dependencias:
   pip install django mysqlclient
4. Configurar la conexión a MySQL en settings.py y ejecutar migraciones:
   python manage.py migrate

## Ejecución del proyecto
python manage.py runserver

Luego abrir http://127.0.0.1:8000/ en el navegador web.