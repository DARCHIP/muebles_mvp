# Rollback Plan

Si una versión falla en producción:

1. Identificar versión estable anterior
2. Re-desplegar imagen anterior
3. Validar endpoint /health
4. Revisar logs
5. Documentar incidente y causa raíz