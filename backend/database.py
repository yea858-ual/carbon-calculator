import sqlite3

DB_NAME = "carbon_calculator.db"

# ===========================
# CONEXIÓN
# ===========================
def get_connection():
    """Devuelve una nueva conexión a la base de datos."""
    return sqlite3.connect(DB_NAME)

# ===========================
# MODELOS
# ===========================
def get_all_models():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM modelos")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]
    conn.close()
    return [dict(zip(columns, row)) for row in rows]

def get_model_by_id(model_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM modelos WHERE id_modelo = ?", (model_id,))
    row = cursor.fetchone()
    if row is None:
        conn.close()
        return None
    columns = [col[0] for col in cursor.description]
    conn.close()
    return dict(zip(columns, row))

# ===========================
# REGIONES
# ===========================
def get_region_factor(region_name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT intensidad_carbono_kg_kwh FROM factores_region WHERE nombre_region = ?",
        (region_name,)
    )
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None

def get_region_id(region_name):
    """Devuelve el ID de la región a partir de su nombre."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id_region FROM factores_region WHERE nombre_region = ?",
        (region_name,)
    )
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None

def get_all_regions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM factores_region")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]
    conn.close()
    return [dict(zip(columns, row)) for row in rows]

# ===========================
# EQUIVALENCIAS
# ===========================
def get_all_equivalences():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM equivalencias")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]
    conn.close()
    return [dict(zip(columns, row)) for row in rows]

# ===========================
# LOG DE CONSULTAS
# ===========================
def log_calculation(data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO consultas_log (
            fecha_timestamp,
            id_modelo,
            id_region,
            tokens_entrada,
            tokens_salida,
            co2_kg
        ) VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["fecha_timestamp"],
        data["id_modelo"],
        data["id_region"],
        data["tokens_entrada"],
        data["tokens_salida"],
        data["co2_kg"]
    ))
    conn.commit()
    conn.close()
