# Sistema de Venta de Muebles - MVP V2

## Descripción
Sistema web sencillo para:
- registrar productos
- editar productos
- eliminar productos
- registrar clientes
- editar clientes
- eliminar clientes
- registrar ventas
- descontar stock
- visualizar auditoría mínima

## Tecnologías
- Python
- Flask
- Flask-SQLAlchemy
- MySQL
- Docker
- GitHub Actions

## Ejecución local
1. Copiar `.env.example` a `.env`
2. Ejecutar:
   docker compose up --build
3. En otra terminal:
   flask --app run.py seed
4. Abrir:
   http://localhost:5000

## Funcionalidades nuevas V2
- Editar y eliminar productos
- Editar y eliminar clientes
- Validaciones más limpias
- Logging básico de requests
- Auditoría mínima en base de datos
- Dashboard inicial
- Seed de datos
- Tests con SQLite en memoria

## Condiciones de configuración del software cubiertas
- Control de cambios formal con PR + CI
- Artefacto inmutable con Docker
- Configuración por entornos con variables `.env`
- Secretos fuera de Git
- Release management
- Rollback documentado
- Observabilidad mínima con /health y logs
- Métricas DORA básicas con script