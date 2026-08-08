nombre1=input("¿Como se llamara el jugador 1?")
nombre2=input("¿Como se llamara el jugador 2?")

jugador1=input ("hola jugador 1! ¿Que eliges?¿ Piedra, papel o tijeras?")
jugador2=input ("hola jugador 2! ¿Que eliges? ¿Piedra, papel o tijeras?")
condicion1= (jugador1 == "piedra"and jugador2== "tijeras")  
condicion2 =(jugador1 == "papel" and jugador2 =="piedra")
condicion3 =(jugador1 == "tijeras" and jugador2 == "papel")
if jugador1 == jugador2: 
    print("ha sido un empate")
elif condicion1 or condicion2 or condicion3 :
    print ("Ha ganado: ",nombre1)
else:
    print("ha ganado:", nombre2)
    