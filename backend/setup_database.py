import sqlite3
import csv
import os

DB_NAME = "carbon_calculator.db"

# ===========================
# CONEXIÓN
# ===========================
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# ===========================
# CREAR TABLAS
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS modelos (
    id_modelo INTEGER PRIMARY KEY,
    nombre_modelo TEXT,
    proveedor TEXT,
    parametros TEXT,
    kwh_por_millon_tokens REAL,
    fecha_actualizacion TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS factores_region (
    id_region INTEGER PRIMARY KEY,
    nombre_region TEXT,
    intensidad_carbono_kg_kwh REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS equivalencias (
    id_equivalencia INTEGER PRIMARY KEY,
    tipo TEXT,
    factor_conversion REAL,
    unidad TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS consultas_log (
    id_consulta INTEGER PRIMARY KEY,
    fecha_timestamp TEXT,
    id_modelo INTEGER,
    id_region INTEGER,
    tokens_entrada INTEGER,
    tokens_salida INTEGER,
    co2_kg REAL,
    FOREIGN KEY (id_modelo) REFERENCES modelos(id_modelo),
    FOREIGN KEY (id_region) REFERENCES factores_region(id_region)
)
""")

print("Tablas creadas correctamente.")

# ===========================
# LIMPIAR TABLAS (IMPORTANTE)
# ===========================
cursor.execute("DELETE FROM modelos")
cursor.execute("DELETE FROM factores_region")
cursor.execute("DELETE FROM equivalencias")
print("Datos antiguos borrados de modelos, factores_region y equivalencias.")

# ===========================
# FUNCION PARA POBLAR DESDE CSV
# ===========================
def populate_table(csv_file, table_name):
    if not os.path.exists(csv_file):
        print(f"Archivo no encontrado: {csv_file}")
        return
    with open(csv_file, "r", encoding="utf-8") as f:
        dr = csv.DictReader(f, delimiter=';')
        to_db = [tuple(i.values()) for i in dr]
        if not to_db:
            print(f"No hay datos en {csv_file}")
            return
    placeholders = ", ".join(["?"] * len(to_db[0]))
    cursor.executemany(f"INSERT INTO {table_name} VALUES ({placeholders})", to_db)
    print(f"Tabla '{table_name}' poblada con éxito desde {csv_file}")


# ===========================
# POBLAR TABLAS
# ===========================
populate_table("data/models_data.csv", "modelos")
populate_table("data/regions_data.csv", "factores_region")
populate_table("data/equivalencias.csv", "equivalencias")

# ===========================
# GUARDAR Y CERRAR
# ===========================
conn.commit()
conn.close()
print("Base de datos poblada correctamente.")
