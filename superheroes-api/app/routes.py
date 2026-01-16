from flask import Blueprint, jsonify, request, abort
from app import db
from app.models import Hero, Power, HeroPower

main = Blueprint('main', __name__)

@main.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict() for hero in heroes])

@main.route('/heroes/<int:id>', methods=['GET'])
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        abort(404, description="Hero not found")
    return jsonify(hero.to_dict_with_powers())

@main.route('/powers', methods=['GET'])
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers])

@main.route('/powers/<int:id>', methods=['GET'])
def get_power(id):
    power = Power.query.get(id)
    if not power:
        abort(404, description="Power not found")
    return jsonify(power.to_dict())

@main.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        abort(404, description="Power not found")

    data = request.get_json()
    if not data:
        abort(400, description="No data provided")

    description = data.get('description')
    if description is None:
        abort(400, description="Description is required")

    try:
        power.description = description
        db.session.commit()
        return jsonify(power.to_dict())
    except ValueError as e:
        abort(400, description=str(e))

@main.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.get_json()
    if not data:
        abort(400, description="No data provided")

    strength = data.get('strength')
    power_id = data.get('power_id')
    hero_id = data.get('hero_id')

    if not all([strength, power_id, hero_id]):
        abort(400, description="Strength, power_id, and hero_id are required")

    hero = Hero.query.get(hero_id)
    if not hero:
        abort(404, description="Hero not found")

    power = Power.query.get(power_id)
    if not power:
        abort(404, description="Power not found")

    try:
        hero_power = HeroPower(strength=strength, hero_id=hero_id, power_id=power_id)
        db.session.add(hero_power)
        db.session.commit()
        return jsonify(hero_power.to_dict()), 201
    except ValueError as e:
        abort(400, description=str(e))
