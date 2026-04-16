from flask import Blueprint, request
from cachorro_controllers import (
    listar_cachorros,
    buscar_cachorro,
    cadastrar_cachorro,
    atualizar_cachorro,
    remover_cachorro
)

cachorro_routes = Blueprint('cachorro_routes', __name__)


@cachorro_routes.route('/cachorros', methods=['GET'])
def get_cachorros():
    return listar_cachorros()


@cachorro_routes.route('/cachorros/<int:cachorro_id>', methods=['GET'])
def get_cachorro(cachorro_id):
    return buscar_cachorro(cachorro_id)


@cachorro_routes.route('/cachorros', methods=['POST'])
def post_cachorro():
    return cadastrar_cachorro(request.get_json())


@cachorro_routes.route('/cachorros/<int:cachorro_id>', methods=['PUT'])
def put_cachorro(cachorro_id):
    return atualizar_cachorro(cachorro_id, request.get_json())


@cachorro_routes.route('/cachorros/<int:cachorro_id>', methods=['DELETE'])
def delete_cachorro(cachorro_id):
    return remover_cachorro(cachorro_id)