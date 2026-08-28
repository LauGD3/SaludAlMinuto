import os
import pymysql

class Database:
    def __init__(self):
        self.host = os.getenv("DB_HOST", "localhost")
        self.user = os.getenv("DB_USER", "appuser")
        self.password = os.getenv("DB_PASSWORD", "apppassword")
        self.db_name = os.getenv("DB_NAME", "sistema_usuarios")
        self.port = int(os.getenv("DB_PORT", 3306))

    def get_connection(self):
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.db_name,
            port=self.port,
            cursorclass=pymysql.cursors.DictCursor
        )

    def init_db(self):
        connection = self.get_connection()
        try:
            with connection.cursor() as cursor:
                personales = [
                    "nombre", "apellido", "tipo_documento", "numero_documento",
                    "fecha_nacimiento", "genero", "estado_civil", "nacionalidad",
                    "direccion", "ciudad", "departamento", "telefono",
                    "correo", "ocupacion", "nivel_educativo"
                ]
                cols_personales = ", ".join([f"{col} VARCHAR(255)" for col in personales])

                cols_sino = ", ".join([f"q{i} VARCHAR(10)" for i in range(1, 31)])

                cols_copagos = []
                for i in range(1, 5):
                    cols_copagos.extend([
                        f"copago{i}_servicio VARCHAR(255)",
                        f"copago{i}_monto VARCHAR(100)",
                        f"copago{i}_fecha VARCHAR(100)",
                        f"copago{i}_estado VARCHAR(50)"
                    ])
                cols_financieras = ", ".join(cols_copagos)

                sql = f"""
                    CREATE TABLE IF NOT EXISTS usuarios (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        {cols_personales},
                        {cols_sino},
                        {cols_financieras},
                        fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                """
                cursor.execute(sql)
            connection.commit()
        finally:
            connection.close()