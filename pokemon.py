import random

import requests
#daño = ((potencia ataque x ataque atacante) / defensa defensor) x muiltiplicador
#o mas simple -> poder de movimiento + base_stat de ataque - base_stat de defensa de rival

class Pokemon:
    def __init__(self, nombre, descripcion, movimientos, tipos, stats):
        self.nombre = nombre
        self.descripcion = descripcion
        self.movimientos = movimientos
        self.tipos = tipos
        self.stats = stats

        self.esta_vivo = True

    def __str__(self):
        return (f"{self.nombre.upper()}. Stats: {self.stats}. Tipo(s): {self.tipos}. "
                f"Movimiento(s): {self.movimientos} Descripcion: {self.descripcion}.")

    def atacar(self , rival):
        r = random.randint(0,len(self.movimientos))
        mov = self.movimientos[r]
        daño = (mov['move_power'] + self.stats['attack']) - rival.stats['defense']

        print(f"\n{self.nombre} usa {mov['move_name']}!")
        rival.recibir_daño(daño)
        
        self.movimientos[r]["move_pp"]-=1
        if self.movimientos[r]["move_pp"] == 0:
            self.movimientos.pop(r)

    def recibir_daño(self, daño):
        self.stats['hp']-=daño
        print(f"¡{self.nombre} recibe {daño} de daño! HP restante: {self.stats['hp']}")

        if self.stats['hp'] <= 0:
            self.stats['hp'] = 0
            self.esta_vivo = False

    #    self.defender()
    #def defender(self):

    def instanciar_pokemon(nombre):
        #datos Pokemon
        data = requests.get(f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}").json()
        #detalles del primer movimiento
        data_desc = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{nombre.lower()}").json()
        moves = []
        if data['moves']:
            for i in range (0, len(data['moves'])):
                move_data = requests.get(data['moves'][i]['move']['url']).json()
                moves.append(move_data)

        pokemon_dict = {
            "nombre": data['name'],
            "descripcion": data_desc['flavor_text_entries'][0]['flavor_text'],

            "movimientos": [
                {
                    "move_name": i['name'], #"move_name": moves[i]['name'],
                    "move_power": i['power'] if i['power'] else 10,
                    "move_pp": i['pp'] #puntos de poder (num de veces que puede usar ese move)
                }
                for i in moves #for i in range(0, len(moves))
            ],

            "tipos": [i['type']['name'] for i in data['types']],
            "stats": {i['stat']['name']: i['base_stat'] for i in data['stats']}
        }

        return Pokemon(pokemon_dict['nombre'], pokemon_dict['descripcion'],
                       pokemon_dict['movimientos'], pokemon_dict['tipos'], pokemon_dict['stats'])

