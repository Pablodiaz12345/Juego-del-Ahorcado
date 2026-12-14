import random

def jugar_ahorcado():
    # lista de palabras
    palabras=["ecuador","guayaquil","quito","zaruma","computadora","programacion","desarrollo","github","internet","python"]
    palabra_secreta=random.choice(palabras)
    letras_adivinadas=[]
    intentos=6
    letras_usadas=[]
    print("¡Bienvenido al juego del ahorcado!")
    print("_" * 45)
    # Bucle principal del juego
    while intentos > 0:
        # Mostrar palabras con guiones
        palabra_mostrar=""
        print("/npalabra:"+palabra_mostrar)
    print(f"Letras usadas:{','.join(letras_usadas)if letras_usadas else'Ninguna'}")
    print("etapas"[6-intentos])
    # Verificar si ganó
    if"_"not in palabra_mostrar:
        print("¡¡FELICIDADES!! ¡Has ganado")
        print(f"La palabra era: {palabra_secreta.upper()}")
        breakpoint
        # Pedir letra al jugador
        letra=input("Ingresa una letra:").lower()
        # Validaciones
        if len(letra) !=1 or not letra.isalpha():
            print("Por favor, escribe UNA sola letra.")
            continue
        if letra in letras_usadas:
            print("Ya usastes esa letra. Intenta con otra.")
            continue:
        letras_usadas.append(letra)
        # Comprobar si la letra está en la palabra
        if letra in palabra_secreta:
            letras_adivinadas.append(letra)
            print("¡Bien! La letra está en la palabra.")
        else:
            intentos -=1
            print("Oh no ... esa letra no está.")
            # Si perdió
            if intentos==0:
                print("etapas"[6])
                print(f"La palabra era: {palabra_secreta.upper()}")
                print("¡Inténtalo de nuevo!")
                # iniciar el juego
                if __name__=="__main__":
                    while True:
                        jugar_ahorcado()
                        otra=input("/n¿Jugar otra vez?(si/no):").lower()
                        if otra !="s":
                            print("¡Gracias por jugar!")






