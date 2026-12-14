import random

# ==========================================
# 3. CAPA DE DATOS (Memoria Local)
# ==========================================
opciones = ["piedra", "papel", "tijera"]
historial = []
victorias = 0
derrotas = 0
empates = 0


# ==========================================
# 2. CAPA LÓGICA (Reglas del juego)
# ==========================================
def obtener_jugada_pc():
    """Genera la jugada aleatoria de la computadora."""
    return random.choice(opciones)


def evaluar_ganador(jugador, pc):
    """Compara jugadas usando estructuras condicionales."""
    if jugador == pc:
        return "Empate"
    elif (
        (jugador == "piedra" and pc == "tijera")
        or (jugador == "papel" and pc == "piedra")
        or (jugador == "tijera" and pc == "papel")
    ):
        return "Ganaste"
    else:
        return "Perdiste"


# ==========================================
# 1. CAPA DE PRESENTACIÓN (Consola)
# ==========================================
def mostrar_resumen(lista_historial, vic, der, emp):
    """Muestra el marcador final y el total de rondas con len()."""
    print("\n=== MARCADOR FINAL ===")
    print("Total de rondas jugadas:", len(lista_historial))
    print(f"Victorias: {vic} | Derrotas: {der} | Empates: {emp}")
    print("Historial:", lista_historial)


def iniciar_juego():
    """Controla el ciclo principal de rondas (estructura repetitiva)."""
    global historial, victorias, derrotas, empates
    print("=== BIENVENIDO A PIEDRA, PAPEL O TIJERA ===")

    while True:
        jugada = input("\nElige piedra, papel, tijera (o 'salir'): ").strip().lower()

        if jugada == "salir":
            break

        if jugada not in opciones:
            print("Opción inválida. Escribe piedra, papel o tijera.")
            continue

        jugada_pc = obtener_jugada_pc()
        print("La computadora eligió:", jugada_pc)

        resultado = evaluar_ganador(jugada, jugada_pc)
        print("Resultado:", resultado)

        # Concatenación de listas (+) para guardar el historial
        historial = historial + [resultado]

        if resultado == "Ganaste":
            victorias = victorias + 1
        elif resultado == "Perdiste":
            derrotas = derrotas + 1
        else:
            empates = empates + 1

    mostrar_resumen(historial, victorias, derrotas, empates)


# Punto de entrada del programa
if __name__ == "__main__":
    iniciar_juego()