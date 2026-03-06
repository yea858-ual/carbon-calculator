# API Carbon Calculator

## GET /

**Descripción:** endpoint raíz
**Response:**
```json
{"message": "Carbon Calculator API running"}

GET /models
Descripción: devuelve todos los modelos disponibles
 Response 200: lista de modelos
 Response 404: no hay modelos disponibles

GET /regions
Descripción: devuelve todas las regiones disponibles
 Response 200: lista de regiones
 Response 404: no hay regiones disponibles

POST /calculate
Descripción: calcula CO₂ y equivalencias
 Request:
{
 "tokens_input": 1000,
 "tokens_output": 2000,
 "model_id": 1,
 "region": "España"
}
Response 200:
{
 "calculation": {"tokens_total":3000, "kwh":0.012, "co2_kg":0.003},
 "equivalences": {"car_km":0.015,"streaming_hours":0.009}
}
Errores posibles:
400 → tokens negativos


404 → modelo o región no encontrados


500 → error interno de cálculo



POST /compare
Descripción: compara dos escenarios
 Request:
{
 "scenario1":{"tokens_input":1000,"tokens_output":2000,"model_id":1,"region":"España"},
 "scenario2":{"tokens_input":1500,"tokens_output":2500,"model_id":2,"region":"España"}
}
Response 200: incluye scenario1, scenario2 y difference

POST /simulate
Descripción: simula CO₂ de curso completo
 Request:
{
 "num_students": 10,
 "activities":[{"name":"Actividad 1","model_id":1,"tokens_per_student":500,"frequency":"weekly","weeks":6}],
 "region":"ES"
}
Response 200: incluye total_co2_kg, per_student_co2_kg, equivalences y breakdown_by_activity
 Errores posibles:
400 → num_students <= 0 o tokens negativos


404 → modelo o región no encontrados
