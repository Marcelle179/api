from flask import jsonify
from config import db
from models_cachorro import Cachorro


def listar_cachorros():
    cachorros = Cachorro.query.order_by(Cachorro.nome).all()

    return jsonify({
        'sucesso': True,
        'mensagem': 'Lista de cachorros cadastrados.',
        'dados': [c.to_dict() for c in cachorros]
    }), 200


def buscar_cachorro(cachorro_id):
    cachorro = Cachorro.query.get(cachorro_id)

    if not cachorro:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Cachorro não encontrado.',
            'dados': {}
        }), 404

    return jsonify({
        'sucesso': True,
        'mensagem': 'Cachorro encontrado com sucesso.',
        'dados': cachorro.to_dict()
    }), 200


def cadastrar_cachorro(data):
    if not data:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Dados não enviados.'
        }), 400

    nome = data.get('nome')
    raca = data.get('raca')
    idade = data.get('idade')

    if not nome or not raca or idade is None:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Preencha nome, raça e idade.'
        }), 400

    if idade < 0:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Idade inválida.'
        }), 400

    novo_cachorro = Cachorro(
        nome=nome,
        raca=raca,
        idade=idade
    )

    db.session.add(novo_cachorro)
    db.session.commit()

    return jsonify({
        'sucesso': True,
        'mensagem': 'Cachorro cadastrado com sucesso.',
        'dados': novo_cachorro.to_dict()
    }), 201


def atualizar_cachorro(cachorro_id, data):
    cachorro = Cachorro.query.get(cachorro_id)

    if not cachorro:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Cachorro não encontrado.'
        }), 404

    if not data:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Dados não enviados.'
        }), 400

    if 'nome' in data:
        cachorro.nome = data['nome']

    if 'raca' in data:
        cachorro.raca = data['raca']

    if 'idade' in data:
        if data['idade'] < 0:
            return jsonify({
                'sucesso': False,
                'mensagem': 'Idade inválida.'
            }), 400

        cachorro.idade = data['idade']

    db.session.commit()

    return jsonify({
        'sucesso': True,
        'mensagem': 'Cachorro atualizado com sucesso.',
        'dados': cachorro.to_dict()
    }), 200


def remover_cachorro(cachorro_id):
    cachorro = Cachorro.query.get(cachorro_id)

    if not cachorro:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Cachorro não encontrado.'
        }), 404

    db.session.delete(cachorro)
    db.session.commit()

    return jsonify({
        'sucesso': True,
        'mensagem': 'Cachorro removido com sucesso.'
    }), 200