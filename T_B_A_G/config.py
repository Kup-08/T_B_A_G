global Player, Inventory, Items
Player = {
    'name': '',
    'level': 1, 
    'health': 100,
    'strength': 10,
    'stamina': 10,
    'defense': 5,
    'gold': 50,
    'enemys_defeated': 0,
}
Inventory = [
   #0:name 1:type, 2:damage, 3:healing, 4:durability, 5:cost
   ['fist', 'weapon', 5, 0, 999999999999, 0]
]

Items = [    
    #0:name 1:type, 2:damage, 3:healing, 4:durability, 5:cost
    ['common_sword', 'weapon', 10, 0, 100, 20],
    ['wooden_shield', 'armor', 0, 0, 150, 15],
    ['small_health_potion', 'potion', 0, 20, 1, 5]
]

Enemies = [
    #0:name 1:level, 2:health, 3:strength, 4:stamina, 5:defense, 6:gold_reward
    ['goblin', 1, 50, 8, 8, 3, 10],
    ['orc', 2, 80, 12, 10, 5, 20],
    ['troll', 3, 120, 15, 12, 8, 30]
]