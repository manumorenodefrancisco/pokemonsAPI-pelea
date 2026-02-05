from pokemon import Pokemon

print("* PELEA ENTRE POKEMONS *")

#poke2 = Pokemon.instanciar_pokemon("poke2")
poke1 = Pokemon.instanciar_pokemon(input("Escribe primer pokemon -> "))
poke2 = Pokemon.instanciar_pokemon(input("Escribe segundo pokemon -> "))

if poke1.stats["speed"] > poke2.stats["speed"]:
    while poke1.esta_vivo and poke2.esta_vivo:
        poke1.atacar(poke2)
        if poke2.esta_vivo:
            poke2.atacar(poke1)
else:
    while poke1.esta_vivo and poke2.esta_vivo:
        poke2.atacar(poke1)
        if poke1.esta_vivo:
            poke1.atacar(poke2)
print(f"\nGANADOR: {poke1.nombre if poke1.esta_vivo else poke2.nombre}")

# Compara la estadística de Speed (Velocidad). El más rápido ataca primero.
