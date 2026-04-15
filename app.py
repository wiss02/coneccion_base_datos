import sqlite3 #importamos para la coneccion a la base de datos 


# 1. Conexión
conn = sqlite3.connect('instituto.db')

# 2. LIMPIEZA (Opcional: borra todo para empezar de cero cada vez que des Play)
conn.execute("DROP TABLE IF EXISTS inscripciones")
conn.execute("DROP TABLE IF EXISTS estudiantes")
conn.execute("DROP TABLE IF EXISTS cursos")

import sqlite3

# 1. Conexión a la base de datos
conn = sqlite3.connect('instituto.db')

# 2. Habilitar llaves foráneas (Importante para las relaciones)
conn.execute("PRAGMA foreign_keys = ON;")

# 3. Creación de tablas con "IF NOT EXISTS"
conn.execute("""
    CREATE TABLE IF NOT EXISTS cursos (
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
""")

conn.execute("""
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento TEXT
    )
""")

conn.execute("""
    CREATE TABLE IF NOT EXISTS inscripciones (
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
""")

# 4. INSERCIÓN DE DATOS
conn.execute("INSERT INTO cursos "
"(id, descripcion, horas) VALUES "
"(1, 'Java principiante', 20)")
conn.execute("INSERT INTO cursos "
"(id, descripcion, horas) VALUES "
"(2, 'Python de 0 a experto', 40)")

conn.execute("INSERT INTO estudiantes"
" (id, nombre, apellidos, fecha_nacimiento) VALUES (1, 'Bruno', 'Diaz', '1980-12-20')")

conn.execute("INSERT INTO inscripciones"
" (fecha, curso_id, estudiante_id)" \
" VALUES ('2024-10-31', 1, 1)")
conn.execute("INSERT INTO inscripciones "
"(fecha, curso_id, estudiante_id) " \
"VALUES ('2024-10-31', 2, 1)")

# 5. GUARDAR Y MOSTRAR
conn.commit()

print("--- ESTUDIANTES ---")
for fila in conn.execute("SELECT * FROM estudiantes"):
    print(fila)

print("\n--- INSCRIPCIONES ---")
for fila in conn.execute("SELECT * FROM inscripciones"):
    print(fila)

conn.close()