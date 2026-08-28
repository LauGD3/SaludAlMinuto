from app.models.usuario_model import UsuarioModel

class UsuarioController:
    def __init__(self):
        self.model = UsuarioModel()

    def listar_usuarios(self):
        usuarios = self.model.obtener_todos()
        for u in usuarios:
            if u.get('fecha_registro'):
                u['fecha_registro'] = str(u['fecha_registro'])
        return usuarios

    def crear_usuario(self, datos):
        if not datos:
            return {"error": "No se enviaron datos"}, 400

        # Validar campos obligatorios según app.py
        nombre = datos.get("nombre")
        apellido = datos.get("apellido")
        documento = datos.get("numero_documento")

        if not nombre or not apellido or not documento:
            return {"error": "Los campos 'nombre', 'apellido' y 'numero_documento' son obligatorios."}, 400

        try:
            self.model.guardar(datos)
            return {"mensaje": "Usuario registrado correctamente con todos sus datos"}, 201
        except Exception as e:
            return {"error": f"Error al guardar en base de datos: {str(e)}"}, 500