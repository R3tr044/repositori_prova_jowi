# Introduir numero
def introduir_int_segur(missatge, minim=None, maxim=None): 
    """
    Demana a l'usuari un número enter de forma segura.
    """
    num_correcte = False # variable que indica si el número introduit és correcte
    while not num_correcte: # mentre el número introduit no és correcte
        n = int(input(missatge)) # pregunta el numero a introduir
        if minim is not None: # comproba si "minim" te algun numero assignat
            if maxim is not None: # despres comproba si "maxim" tambe te algun numero assignat
                if n >= minim and n <= maxim: # si el número introduit es correcte
                    return n # retorna el número introduit
                else: # si el número introduit no es correcte
                    print("El valor introduit no es correcte") # ho indica a l'usuari
            else: # si no s'ha assignat "maxim"
                if n >= minim: # si el número introduit es correcte
                    return n # retorna el número introduit
                else: # si el número introduit no es correcte
                    print("El valor introduit es menor al minim indicat") # ho indica a l'usuari
        elif maxim is not None: # si no s'ha assignat "minim"
            if n <= maxim: # i el numero es correcte 
                return n # retorna el numero introduit
            else: # si el número introduit no es correcte
                print("El valor introduit es major al maxim indicat") # ho indica
        else: # si no s'ha assignat "minim" ni "maxim"
            return n # retorna n directament

def comptador_majuscules_minuscules(cadena): 
    """
    compta les lletres majuscules i minuscules d'una cadena
    """
    majuscules = 0 # comptador de majuscules
    minuscules = 0 # comptador de minuscules
    for ll in cadena: # per cada lletra de la cadena 
        if ll.isupper(): # si la lletra és majúscula
            majuscules += 1 # incrementa el comptador de majuscules
        else: # si no és majúscula
            minuscules += 1 # augmenta el comptador de minuscules 
    return majuscules, minuscules # retorna els comptadors de majuscules i minuscules

def calcular_anys_traspas(any):
    """
    Determinar si un any es de traspas
    """
    return any % 400 == 0 or any % 4 == 0 and any % 100 != 0 # return amb el calcul per sapiguer si es un any de traspas

def comptar_dies_mes(mes, any):
    """
    Retorna el nombre de dies d'un mes en un any determinat
    """
    dies_mes = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] #  llista amb els dies de cada mes
    if mes == 2: # si es el mes de febrer
        if calcular_anys_traspas(any): # comproba si l'any introduit es de traspas
            return 29 # retorna el nombre de dies del mes
        else: # si no es un any de traspas
            return 28 # retorna el nombre de dies del mes
    else: # si no es el mes de febrer
        return dies_mes[mes] # retorna directament el nombre de dies del mes

def comprovar_num_perfecte(numero): 
    """
    Comprova si un numero es perfecte
    """
    suma = 0 # variable que guardara la suma total
    for i in range(1, numero): # per cada numero entre 1 i el numero introduit
        if numero % i == 0: # si el numero introduit es divisible per el numero actual
            suma += i # suma el numero actual
    if suma == numero: # si la suma total es igual al numero introduit
        return True # retorna True
    else: # si no es un numero perfecte
        return False # retorna False
    
def menu():
    """
    conte el menu principal per seleccionar la funcio a executar
    """
    menu_actiu = True # variable que indica si el menu esta actiu
    while menu_actiu: # mentre el menu estigui actiu
        print("") 
        print("===========")
        print("Funcions 2")
        print("===========")
        print("1. Numero")
        print("2. Comptador majuscules i minuscules")
        print("3. Calculadora d'anys de traspas")
        print("4. Dies del mes")
        print("5. Verificar numero perfecte")
        print("0. Sortir")
    
        opcio = input("Opcio: ") # pregunta l'opcio a executar
        
        if opcio == "1": # si l'opcio es "1"
            valor = introduir_int_segur("Introdueix la teva edat: ", 10, 100) # variable que executa la funcio introduir_int_segur
            print(f"La teva edat es {valor}") # imprimeix el resultat 
        
        elif opcio == "2":  # si l'opcio es "2"
            cadena = input("Introdueix una cadena: ") # variable que pregunta la cadena a comptar
            m,n = comptador_majuscules_minuscules(cadena) # executa la funcio "comptador_majuscules_minuscules" i desa els resultat a m i n
            print(f"Hi ha un total de {m} majuscules i {n} minuscules") # imprimeix el resultat
        
        elif opcio == "3": # si l'opcio es "3"
            any = int(input("Introdueix l'any de traspas: ")) # pregunta l'any de traspas i el desa a "any"
            traspas = calcular_anys_traspas(any) # variable que executa la funcio "calcular_anys_traspas" amb l'any anteriorment desat i desa el resultat a "traspas"
            print (traspas) # imprimeix el resultat
        
        elif opcio == "4": # si l'opcio es "4"
            mes = int(input("Introdueix un mes: ")) # pregunta el mes i el desa a "mes"
            any = int(input("Introdueix l'any: ")) # pregunta l'any i el desa a "any"
            dies_mes = comptar_dies_mes(mes, any) # executa la funcio "comptar_dies_mes" amb el mes i l'any anteriorment desats i desa el resultat a "dies_mes"
            print(dies_mes) # imprimeix el resultat 
        elif opcio == "5": # si l'opcio es "5"
            numero = int(input("Introdueix el numero a comprobar: ")) # pregunta el numero a comprobar i el desa a "numero"
            comprobar = comprovar_num_perfecte(numero) # variable que executa la funcio "comprovar_num_perfecte" amb el numero anteriorment desat i desa el resultat a "comprobar"
            print(comprobar) # imprimeix el resultat
        elif opcio == "0": # si l'opcio es "0"
            menu_actiu = False # canvia el valor de la variable "menu_actiu" a "false" per sortir del menu
        else: # si no es ninguna de les opcions
            print("Opcio incorrecte") # indica a l'usuari que l'opcio introduida no és correcta
            
if __name__ == "__main__": # funcio main per executar el programa
    menu() # executa la funcio "menu"