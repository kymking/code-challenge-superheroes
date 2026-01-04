from app import create_app, db
from app.models import Hero, Power, HeroPower

app = create_app()

with app.app_context():
    print("Clearing db...")
    HeroPower.query.delete()
    Hero.query.delete()
    Power.query.delete()
    
    print("Seeding heroes...")
    heroes_data = [
        {"name": "Kamala Khan", "super_name": "Ms. Marvel"},
        {"name": "Doreen Green", "super_name": "Squirrel Girl"},
        {"name": "Gwen Stacy", "super_name": "Spider-Gwen"},
        {"name": "Janet Van Dyne", "super_name": "The Wasp"},
        {"name": "Wanda Maximoff", "super_name": "Scarlet Witch"},
        {"name": "Carol Danvers", "super_name": "Captain Marvel"},
        {"name": "Jean Grey", "super_name": "Dark Phoenix"},
        {"name": "Ororo Munroe", "super_name": "Storm"},
        {"name": "Kitty Pryde", "super_name": "Shadowcat"},
        {"name": "Elektra Natchios", "super_name": "Elektra"}
    ]
    
    heroes = []
    for hero_data in heroes_data:
        hero = Hero(**hero_data)
        heroes.append(hero)
    
    db.session.add_all(heroes)
    db.session.commit()
    
    print("Seeding powers...")
    powers_data = [
        {"name": "super strength", "description": "gives the wielder super-human strengths"},
        {"name": "flight", "description": "gives the wielder the ability to fly through the skies at supersonic speed"},
        {"name": "super human senses", "description": "allows the wielder to use her senses at a super-human level"},
        {"name": "elasticity", "description": "can stretch the human body to extreme lengths"}
    ]
    
    powers = []
    for power_data in powers_data:
        power = Power(**power_data)
        powers.append(power)
    
    db.session.add_all(powers)
    db.session.commit()
    
    print("Seeding hero_powers...")
    hero_powers_data = [
        {"strength": "Strong", "hero_id": 1, "power_id": 2},
        {"strength": "Average", "hero_id": 1, "power_id": 4},
        {"strength": "Weak", "hero_id": 2, "power_id": 1},
        {"strength": "Average", "hero_id": 3, "power_id": 3},
        {"strength": "Strong", "hero_id": 4, "power_id": 4},
        {"strength": "Average", "hero_id": 5, "power_id": 1},
        {"strength": "Strong", "hero_id": 6, "power_id": 2},
        {"strength": "Weak", "hero_id": 7, "power_id": 3},
        {"strength": "Average", "hero_id": 8, "power_id": 4},
        {"strength": "Strong", "hero_id": 9, "power_id": 1},
        {"strength": "Average", "hero_id": 10, "power_id": 2}
    ]
    
    hero_powers = []
    for hp_data in hero_powers_data:
        hero_power = HeroPower(**hp_data)
        hero_powers.append(hero_power)
    
    db.session.add_all(hero_powers)
    db.session.commit()
    
    print("Seeding done!")