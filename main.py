from persona import Persona
from tamagotchi import Tamagotchi

mi_tamagotchi = Tamagotchi("Guchi", "Rojo")
persona = Persona("Kevin", "Parada", mi_tamagotchi)

persona.darle_comida()
persona.curarlo()
persona.jugar_con_tamagotchi()
