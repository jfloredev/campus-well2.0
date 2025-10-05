# Sports Events Management API

Este microservicio gestiona eventos deportivos y académicos, así como las inscripciones de estudiantes.

## Características

- **Tecnología**: FastAPI + MySQL
- **Base de datos**: 2 tablas relacionadas (events, registrations)
- **Funcionalidades**:
  - CRUD completo para eventos
  - Gestión de inscripciones de estudiantes
  - Filtrado por tipo de evento
  - Estadísticas básicas
  - Documentación automática con Swagger

## Estructura de la Base de Datos

### Tabla Events
- id (PK, AUTO_INCREMENT)
- name (VARCHAR(255))
- type (VARCHAR(100)) - sport, academic, cultural
- date (DATETIME)
- location (VARCHAR(255))
- created_at (TIMESTAMP)

### Tabla Registrations
- id (PK, AUTO_INCREMENT)
- student_id (INT)
- event_id (INT, FK -> events.id)
- created_at (TIMESTAMP)
- UNIQUE constraint (student_id, event_id)

## Endpoints Principales

### Events
- `GET /events` - Listar eventos con paginación
- `GET /events/{id}` - Obtener evento específico con inscripciones
- `GET /events/type/{type}` - Filtrar eventos por tipo
- `POST /events` - Crear nuevo evento
- `PUT /events/{id}` - Actualizar evento
- `DELETE /events/{id}` - Eliminar evento

### Registrations
- `GET /registrations` - Listar inscripciones
- `GET /registrations/student/{id}` - Inscripciones de un estudiante
- `GET /registrations/event/{id}` - Inscripciones de un evento
- `POST /registrations` - Crear inscripción
- `DELETE /registrations/{id}` - Cancelar inscripción

### Statistics
- `GET /stats/events-count` - Contador de eventos por tipo
- `GET /stats/registrations-count` - Total de inscripciones

## Instalación y Ejecución

### Con Docker Compose (Recomendado)

```bash
# Construir y ejecutar
docker-compose up --build

# Solo ejecutar (si ya está construido)
docker-compose up

# Ejecutar en segundo plano
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar servicios
docker-compose down
```

### Desarrollo Local

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env

# Ejecutar la aplicación
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Acceso a la Documentación

Una vez que el servicio esté ejecutándose:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## Datos de Prueba

El archivo `init.sql` incluye:
- 8 eventos de ejemplo
- Procedimientos para generar 1000+ eventos adicionales
- 25000+ inscripciones de prueba
- Datos ficticios para cumplir con el requisito de 20,000+ registros

## Configuración de Base de Datos

El servicio utiliza MySQL 8.0 con las siguientes credenciales por defecto:
- Database: `sports_db`
- User: `sports_user`
- Password: `sports_password`
- Root Password: `rootpassword`

## Estructura del Proyecto

```
sports-svc/
├── main.py              # Aplicación FastAPI principal
├── database.py          # Configuración de BD y modelos SQLAlchemy
├── schemas.py           # Modelos Pydantic para validación
├── crud.py              # Operaciones CRUD
├── requirements.txt     # Dependencias Python
├── Dockerfile          # Imagen Docker de la aplicación
├── docker-compose.yml  # Configuración multi-contenedor
├── init.sql            # Script inicial de base de datos
├── .env                # Variables de entorno
└── README.md           # Este archivo
```

## API Examples

### Crear un evento
```bash
curl -X POST "http://localhost:8000/events" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Football Championship",
    "type": "sport",
    "date": "2024-12-15T18:00:00",
    "location": "Main Stadium"
  }'
```

### Inscribir estudiante
```bash
curl -X POST "http://localhost:8000/registrations" \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": 12345,
    "event_id": 1
  }'
```

### Obtener eventos de tipo deportivo
```bash
curl "http://localhost:8000/events/type/sport?skip=0&limit=10"
```
