"""
calculations.py

Contiene la lógica principal de cálculo de huella de carbono.
Este archivo NO contiene lógica de API ni de interfaz.
Solo cálculos puros reutilizables.
"""

from backend.database import get_model_by_id, get_region_factor, get_all_equivalences



# =====================================================
# 1️⃣ ESTIMACIÓN DE TOKENS
# =====================================================

def estimate_tokens(text_length, task_type):
    """
    Estima tokens según longitud de texto y tipo de tarea.

    Args:
        text_length (int): número de caracteres o palabras
        task_type (str): 'simple', 'medium', 'complex'

    Returns:
        int: tokens estimados
    """

    if text_length <= 0:
        raise ValueError("La longitud del texto debe ser mayor que 0")

    task_type = task_type.lower()

    if task_type == "simple":
        factor = 1
    elif task_type == "medium":
        factor = 1.5
    elif task_type == "complex":
        factor = 2
    else:
        factor = 1  # valor por defecto

    return int(text_length * factor)


# =====================================================
# 2️⃣ CÁLCULO PRINCIPAL DE CO2
# =====================================================

def calculate_co2(tokens_input, tokens_output, model_id, region):
    """
    Calcula CO₂ emitido por una consulta a un modelo de IA.

    Args:
        tokens_input (int)
        tokens_output (int)
        model_id (int)
        region (str) → nombre_region exacto en BD (ej: 'España', 'Europa', 'USA', 'Global')

    Returns:
        dict:
        {
            'co2_kg': float,
            'kwh': float,
            'tokens_total': int
        }
    """

    if tokens_input < 0 or tokens_output < 0:
        raise ValueError("Los tokens no pueden ser negativos")

    # Obtener datos del modelo desde BD
    model = get_model_by_id(model_id)
    if not model:
        raise ValueError("Modelo no encontrado")

    # Obtener factor de región
    factor_region = get_region_factor(region)
    if factor_region is None:
        raise ValueError("Región no encontrada")

    # Total de tokens
    tokens_total = tokens_input + tokens_output

    # kWh consumidos
    # kwh_por_millon_tokens → está en BD
    kwh = tokens_total * (model["kwh_por_millon_tokens"] / 1_000_000)

    # CO2 en kg
    co2_kg = kwh * factor_region

    return {
        "co2_kg": round(co2_kg, 6),
        "kwh": round(kwh, 6),
        "tokens_total": tokens_total
    }


# =====================================================
# 3️⃣ EQUIVALENCIAS
# =====================================================

def get_equivalences(co2_kg):
    """
    Convierte CO₂ a equivalencias comprensibles.

    Args:
        co2_kg (float)

    Returns:
        dict:
        {
            "km en coche promedio": float,
            "horas de streaming HD": float,
            ...
        }
    """

    if co2_kg < 0:
        raise ValueError("El CO2 no puede ser negativo")

    equivalences = get_all_equivalences()

    results = {}

    for eq in equivalences:
        # Cada equivalencia tiene:
        # tipo
        # factor_conversion
        # unidad
        value = co2_kg * eq["factor_conversion"]
        results[eq["tipo"]] = round(value, 4)

    return results
