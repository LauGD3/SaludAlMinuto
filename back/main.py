from flask import Flask
from app.database import Database
from app.views.usuario_view import usuario_bp

app = Flask(__name__)

# Registrar rutas
app.register_blueprint(usuario_bp)

if __name__ == "__main__":
    # Inicializar base de datos al arrancar
    db = Database()
    try:
        db.init_db()
        print("Base de datos e indices inicializados correctamente.")
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")

    app.run(host="0.0.0.0", port=5000, debug=True)