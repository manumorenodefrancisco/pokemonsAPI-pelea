import random
from pprint import pprint

import requests

#weather_url = "https://www.eltiempo.es/lluvia"
api_url = "https://pokeapi.co/api/v2/"
response = requests.get(api_url)
print(response.text)
#.text -> str, .content -> bytes, .json() -> dict

"""for el in response.json():
    print(f"el -> {el}: {response.json()[el]}")"""

poke=input("Dime un pokemon => \n")
response = requests.get(f"{api_url}/pokemon/{poke}")
#print(response.status_code)
pokemon = response.json()
"""for el in pokemon:
    print(f"- {el} -> {pokemon[el]}")"""
pprint(pokemon)

