from app.database import Database

class UsuarioModel:
    def __init__(self):
        self.db = Database()

    def obtener_todos(self):
        connection = self.db.get_connection()
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM usuarios ORDER BY id;")
                return cursor.fetchall()
        finally:
            connection.close()

    def guardar(self, datos: dict):
        connection = self.db.get_connection()
        try:
            columnas = list(datos.keys())
            valores = list(datos.values())
            placeholders = ", ".join(["%s"] * len(columnas))
            cols_str = ", ".join(columnas)

            sql = f"INSERT INTO usuarios ({cols_str}) VALUES ({placeholders});"

            with connection.cursor() as cursor:
                cursor.execute(sql, valores)
            connection.commit()
            return True
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            connection.close()