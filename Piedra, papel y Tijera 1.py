import random

#opciones validas del juego
OPCIONES = ("piedra", "papel", "tijera")

def evaluar_ronda(jugador: str, cpu: str) -> str:
    """compara la eleccion del jugador y la CPU y devuelve "empate", "jugador" o "cpu"."""
    if jugador == cpu:
        return "empate"

    #condiciones en las que gana el jugador
    gana_jugador =(
        (jugador == "piedra" and cpu == "tijera")
        or (jugador == "papel" and cpu == "piedra")
        or (jugador == "tijera" and cpu == "papel")
    )    
    return "jugador" if gana_jugador else "cpu"
def iniciar_juego ()-> None:
    """ejecuta el ciclo principal del juego con marcador y repeticion de rondas."""
    puntos_jugador = 0
    puntos_cpu = 0

    print ("Bienvenido al juego piedra, papel o tijera")

    #bucle principal para jugar varias rondas hasta que el usuario decida salir
    while True:
        jugador = input("Elige (piedra, papel o tijera):").strip().lower()

        #Validar que la entrada este dentro de las opciones permitidas
        if jugador not in OPCIONES:
            print("Opcion no valida. intenta escribiendo piedra, papel o tijera.")
            continue

        #la computadora elige al azar y se muestra su jugada
        cpu = random.choice(OPCIONES)
        print("la computadora eligio:",cpu)

        #Evaluar resultado de la ronda y actualizar el marcador
        resultado = evaluar_ronda(jugador, cpu)
        if resultado == "empate":
            print("empate")
        elif resultado == "jugador":
            puntos_jugador += 1
            print ("ganaste")
        else:
            puntos_cpu += 1
            print("perdiste")

        print(f"marcador actual -> tu: {puntos_jugador} / computadora: {puntos_cpu}")

        #preguntar si desea jugar otra ronda
        seguir = input("quieres jugar otra ronda? (s/n):").strip().lower()
        if seguir != "s":
            break

print("\n=== resultado final ===")
print(f"tu: {puntos_jugador} / computadora: {puntos_cpu}")
print("¡gracias por jugar!")

if __name__ == "__main__":
 iniciar_juego()