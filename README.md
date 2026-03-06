# Carbon Calculator

Proyecto para calcular la huella de carbono del uso educativo de IA.

## Estructura

- backend/: código Python, API y cálculos
- frontend/: interfaz web
- data/: CSV de modelos, regiones y equivalencias
- docs/: documentación 


- Añade sección **Backend**:
```markdown

# Backend

## ejecutar
activar virtualenv y correr:
```bash
uvicorn backend.app:app --reload
endpoints
/ → prueba API

/models → lista de modelos

/regions → lista de regiones

/calculate → calcular CO₂

/compare → comparar escenarios

/simulate → simular curso completo