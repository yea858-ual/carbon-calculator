"""
test_calculations.py

Tests unitarios para el motor de cálculo.
Se ejecuta con: pytest backend/test_calculations.py
"""

import pytest
from calculations import (
    estimate_tokens,
    calculate_co2,
    get_equivalences
)


# =====================================================
# TEST estimate_tokens
# =====================================================

def test_estimate_tokens_simple():
    result = estimate_tokens(100, "simple")
    assert result == 100


def test_estimate_tokens_medium():
    result = estimate_tokens(100, "medium")
    assert result == 150


def test_estimate_tokens_complex():
    result = estimate_tokens(100, "complex")
    assert result == 200


def test_estimate_tokens_invalid_length():
    with pytest.raises(ValueError):
        estimate_tokens(0, "simple")


# =====================================================
# TEST calculate_co2
# =====================================================

def test_calculate_co2_basic():
    result = calculate_co2(
        tokens_input=1000,
        tokens_output=2000,
        model_id=1,
        region="España"
    )

    assert result["tokens_total"] == 3000
    assert result["co2_kg"] > 0
    assert result["kwh"] > 0


def test_calculate_co2_invalid_model():
    with pytest.raises(ValueError):
        calculate_co2(
            tokens_input=1000,
            tokens_output=1000,
            model_id=9999,  # ID inexistente
            region="España"
        )


def test_calculate_co2_invalid_region():
    with pytest.raises(ValueError):
        calculate_co2(
            tokens_input=1000,
            tokens_output=1000,
            model_id=1,
            region="RegionInexistente"
        )


# =====================================================
# TEST get_equivalences
# =====================================================

def test_get_equivalences():
    result = get_equivalences(1)  # 1 kg de CO2

    assert isinstance(result, dict)
    assert len(result) > 0

    # Comprobamos que alguna equivalencia conocida exista
    assert "km en coche promedio" in result


def test_get_equivalences_negative():
    with pytest.raises(ValueError):
        get_equivalences(-1)
