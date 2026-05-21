# Archivo: backend/entrypoint.sh

# 1. Esperar a que la base de datos esté lista
echo "Esperando a que PostgreSQL ($DB_HOST) despierte..."
python -c "
import socket, time, os
db_host = os.environ.get('DB_HOST', 'db') # Toma DB_HOST, si no existe usa 'db'
while True:
    try:
        socket.create_connection((db_host, 5432), timeout=1)
        break
    except OSError:
        time.sleep(1)
"
echo "¡PostgreSQL está listo!"

# 2. Aplicar las migraciones automáticamente
echo "Aplicando migraciones..."
python manage.py migrate

# 3. Crear el superusuario si no existe
echo "Verificando superusuario..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superusuario admin creado (Pass: admin123).')
else:
    print('El superusuario ya existe.')
"

echo "Iniciando servidor Django..."
exec "$@"