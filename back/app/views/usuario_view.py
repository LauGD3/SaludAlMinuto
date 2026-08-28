from flask import Blueprint, request, jsonify
from app.controllers.usuario_controller import UsuarioController

usuario_bp = Blueprint("usuario_bp", __name__)
controller = UsuarioController()

@usuario_bp.route("/api/usuarios", methods=["GET"])
def obtener_usuarios():
    usuarios = controller.listar_usuarios()
    return jsonify(usuarios), 200

@usuario_bp.route("/api/usuarios", methods=["POST"])
def crear_usuario():
    datos = request.get_json()
    respuesta, status = controller.crear_usuario(datos)
    return jsonify(respuesta), status