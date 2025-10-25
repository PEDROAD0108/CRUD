from flask import Blueprint, request, jsonify
from models import db, Publicacion

publicaciones_bp = Blueprint('publicaciones', __name__)

# 🟢 CREATE
@publicaciones_bp.route('/publicaciones', methods=['POST'])
def crear_publicacion():
    data = request.get_json()
    nueva_publicacion = Publicacion(
        titulo=data.get('titulo'),
        contenido=data.get('contenido'),
        autor_id=data.get('autor_id')
    )
    db.session.add(nueva_publicacion)
    db.session.commit()
    return jsonify({'mensaje': 'Publicación creada exitosamente', 'publicacion': nueva_publicacion.to_dict()}), 201


# 🔵 READ - listar todas
@publicaciones_bp.route('/publicaciones', methods=['GET'])
def listar_publicaciones():
    publicaciones = Publicacion.query.all()
    return jsonify([p.to_dict() for p in publicaciones]), 200


# 🔵 READ - obtener una por ID
@publicaciones_bp.route('/publicaciones/<int:id>', methods=['GET'])
def obtener_publicacion(id):
    publicacion = Publicacion.query.get_or_404(id)
    return jsonify(publicacion.to_dict()), 200


# 🟠 UPDATE
@publicaciones_bp.route('/publicaciones/<int:id>', methods=['PUT'])
def actualizar_publicacion(id):
    publicacion = Publicacion.query.get_or_404(id)
    data = request.get_json()
    publicacion.titulo = data.get('titulo', publicacion.titulo)
    publicacion.contenido = data.get('contenido', publicacion.contenido)
    db.session.commit()
    return jsonify({'mensaje': 'Publicación actualizada', 'publicacion': publicacion.to_dict()}), 200


# 🔴 DELETE
@publicaciones_bp.route('/publicaciones/<int:id>', methods=['DELETE'])
def eliminar_publicacion(id):
    publicacion = Publicacion.query.get_or_404(id)
    db.session.delete(publicacion)
    db.session.commit()
    return jsonify({'mensaje': 'Publicación eliminada correctamente'}), 200
