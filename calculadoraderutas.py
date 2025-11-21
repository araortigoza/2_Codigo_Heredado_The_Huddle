import random
import heapq

# SE CREA LA CLASE MAPA
# ESTA CLASE SE ENCARGA EXCLUSIVAMENTE DE TOD@ LO QUE TIENE QUE VER CON EL MAPA
class Mapa:
    # SE DEFINEN LOS ATRIBUTOS DE CLASE
    CAMINO = 0
    EDIFICIO = 1
    AGUA = 2
    ZONAS_BLOQ = 3
    INICIO = 4
    FIN = 5
    RECORRIDO = 6

    # SE CREA EL CONSTRUCTOR DE LA CLASE MAPA
    def __init__(self, filas, columnas):
        # SE DEFINEN LOS ATRIBUTOS DE INSTANCIA
        self.filas = filas
        self.columnas = columnas

        # SE ENCAPSULA LA VARIABLE SELF.TABLERO PARA PROTEGERLO Y QUE NO SE PUEDA ACCEDER A EL FACILMENTE
        self.tablero = self.crear_tablero()

    # ---SE CREAN TODOS LOS METODOS DE LA CLASE MAPA---
    # METODO PARA CREAR EL TABLERO LLENO DE CAMINOS
    def crear_tablero(self):
        tablero = [[self.CAMINO for c in range(self.columnas)] for f in range(self.filas)]
        return tablero


    # METODO PARA AGREGAR AL TABLERO LOS EDIFICIOS
    def crear_rutas_y_obs(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                if f % 3 == 0 or c % 3 == 0: # ESTO HACE QUE CADA 3 FILAS Y CADA 3 COLUMNAS HAYA UN CAMINO
                    self.tablero[f][c] = self.CAMINO
                else:
                    self.tablero[f][c] = self.EDIFICIO


    # METODO PARA CONVERTIR LOS ATRIBUTOS DE CLASE A EMOJIS
    def agregar_emojis(self):
        for f in range(self.filas):
            fila_emojis = []
            for c in range(self.columnas):
                if self.tablero[f][c] == self.INICIO:
                    fila_emojis.append("🚘") # INICIO
                elif self.tablero[f][c] == self.FIN:
                    fila_emojis.append("❎") # FIN
                elif self.tablero[f][c] == self.EDIFICIO:
                    fila_emojis.append("🏠") # EDIFICIO
                elif self.tablero[f][c] == self.CAMINO:
                    fila_emojis.append("⬜") # CAMINO LIBRE/RUTA
                elif self.tablero[f][c] == self.AGUA:
                    fila_emojis.append("💧") # AGUA
                elif self.tablero[f][c] == self.ZONAS_BLOQ:
                    fila_emojis.append("🚧") # ZONAS BLOQUEADAS
                elif self.tablero[f][c] == self.RECORRIDO:
                    fila_emojis.append("🔸") # CAMINO RECORRIDO POR A-STAR

            print(" ".join(fila_emojis))


    # METODO PARA AGREGAR AGUA DE MANERA RANDOM AL TABLERO
    def agregar_agua_random(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                if self.tablero[f][c] == self.CAMINO:
                    if random.random() < 0.15: # AGREGA AGUA A UN 15% DEL TABLERO
                        self.tablero[f][c] = self.AGUA
        self.agregar_emojis() # LLAMA AL METODO AGREGAR_EMOJIS PARA VISUALIZAR EL AGUA AGREGADA


    # METODO PARA VALIDAR LAS COORDENADAS INGRESADAS POR EL USUARIO Y TAMBIEN ACTUA COMO UN MECANISMO DE ENCAPSULAMIENTO (ES UNA PUERTA DE ACCESO CONTROLADA)
    def validar_coordenadas(self, coordenada):
        x, y = coordenada

        if 0 <= x < self.filas and 0 <= y < self.columnas: # VALIDA QUE LA COORDENADA NO SE SALGA DEL TABLERO
            if self.tablero[x][y] == self.CAMINO or self.tablero[x][y] == self.RECORRIDO: # VALIDA QUE LA COORDENADA SEA UN CAMINO LIBRE/RUTA O QUE SEA EL CAMINO RECORRIDO (ESTO LO HAGO ESPECIALMENTE PARA RECALCULAR LA RUTA CON OBST. NUEVOS)
                return True
        return False
    

    # METODO PARA AGREGAR EL INICIO Y FIN ELEGIDOS POR EL USUARIO
    def agregar_inicio_y_fin(self):
        while True:
            fila_inicio, columna_inicio = map(int,input("Ingrese la coordenada del inicio. Ejemplo: (0,0): ").split(","))
            inicio = (fila_inicio, columna_inicio)

            if self.validar_coordenadas(inicio): # LLAMO A MI METODO VALIDAR_COORDENADAS PASANDOLE LA COORDENADA DE "INICIO" ELEGIDO POR EL USUARIO
                self.tablero[fila_inicio][columna_inicio] = self.INICIO
                self.agregar_emojis() # LLAMA AL METODO AGREGAR_EMOJIS PARA VISUALIZAR EL INICIO
                self.inicio = inicio # GUARDO LA COORDENADA DEL INICIO SOLO EN EL CASO DE QUE SEA VALIDO PARA LUEGO UTILIZARLO EN MI CALSE CALCULADORA_DE_RUTA  
                break

            else:
                print("Coordenada invalida, ingrese de nuevo")

        while True:
            fila_fin, columna_fin = map(int, input("Ingrese la coordenada del fin. Ejemplo: (9,9): ").split(","))
            fin = (fila_fin, columna_fin)

            if self.validar_coordenadas(fin): # LLAMO A MI METODO VALIDAR_COORDENADAS PASANDOLE LA COORDENADA DE "FIN" ELEGIDO POR EL USUARIO
                self.tablero[fila_fin][columna_fin] = self.FIN
                self.agregar_emojis() # LLAMA AL METODO AGREGAR_EMOJIS PARA VISUALIZAR EL FIN
                self.fin = fin # GUARDO LA COORDENADA DE FIN SOLO EN EL CASO DE QUE SEA VALIDO PARA LUEGO UTILIZARLO EN MI CALSE CALCULADORA_DE_RUTA 
                break

            else:
                print("Coordenada invalida, ingrese de nuevo")


    # METODO PARA AGREGAR ZONAS BLOQUEADAS ELEGIDOS POR EL USUARIO
    def agregar_zonas_bloq(self):
        while True:
            obst_si_no = input("¿Desea agregar un obstáculo en el tablero? (si/no): ")
            if obst_si_no == "no":
                break
            
            elif obst_si_no == "si":
                fila_obst, columna_obst = map(int, input("Ingrese la coordenada del obstaculo. Ejemplo: (3,3): ").split(","))
                obst_usuario = (fila_obst, columna_obst)

                if self.validar_coordenadas(obst_usuario): # LLAMO A MI METODO VALIDAR_COORDENADAS PASANDOLE LA COORDENADA DE "OBST_USUARIO" ELEGIDO POR EL USUARIO
                    self.tablero[fila_obst][columna_obst] = self.ZONAS_BLOQ
                    self.agregar_emojis() # LLAMA AL METODO AGREGAR_EMOJIS PARA VISUALIZAR EL NUEVO OBSTACULO AGREGADO
                    print("El obstaculo se agrego con exito")

                else:
                    print("Coordenada invalida, vuelva a ingresar")
            
            else:
                print("Caracter invalido, ingrese si o no")


    # METODO PARA MARCAR EL CAMINO RECORRIDO POR A-STAR
    def marcar_camino(self, camino):
        for fila, columna in camino: # RECORRE CADA FILA Y COLUMNA DEL TABLERO DENTRO DE LA LISTA CAMINO (DICHA LISTA SE RETORNA EN A-STAR)
            if (fila, columna) != self.inicio and (fila, columna) != self.fin: # VALIDA QUE NO SEA EL INICIO NI EL FIN PARA NO MARCARLOS
                self.tablero[fila][columna] = self.RECORRIDO


    # METODO PARA LIMPIAR EL CAMINO RECORRIDO ANTERIORMENTE POR A-STAR (ESTO LO UTILIZO EN EL MOMENTO DE RECALCULAR LA RUTA)
    def limpiar_camino(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                if self.tablero[f][c] == self.RECORRIDO:
                    self.tablero[f][c] = self.CAMINO


# SE CREA LA CLASE CALCULADORA DE RUTAS
# ESTA CLASE CALCULA LA RUTA MAS OPTIMA DENTRO DE UN MAPA UTILIZANDO EL ALGORITMO A-STAR
# ESTA CLASE DEPENDE DE LA CLASE MAPA
class Calculadora_de_ruta:
    # SE CREA EL CONSTRUCTOR PARA LA CLASE CALCULADORA DE RUTAS
    def __init__(self, mapa): # EL PARAMETRO MAPA ES OTRO OBJETO CREADO DE LA CLASE MAPA
        # SE CREAN LOS ATRIBUTOS DE INSTANCIA
        self.mapa = mapa # GUARDA EL OBJETO MAPA (ESTO LE PERMITE ACCEDER A CUALQUIER ATRIBUTO O METODO DE MAPA QUE SE ENCUENTRA DENTRO DE OTRA CLASE)
        self.tablero = mapa.tablero # ACCEDE AL TABLERO DEL OBJETO MAPA
        self.inicio = mapa.inicio # ACCEDE AL INICIO DEL OBJETO MAPA
        self.fin = mapa.fin # ACCEDE AL FIN DEL OBJETO MAPA
        # DEFINIMOS LOS PESOS DE CADA CELDA TRANSITABLE
        self.pesos = {
            mapa.CAMINO: 1,
            mapa.AGUA: 5
        }
        self.ZONAS_BLOQ = mapa.ZONAS_BLOQ # ACCEDE A LAS ZONAS BLOQUEADAS DENTRO DEL OBJETO MAPA
        self.EDIFICIO = mapa.EDIFICIO # ACCEDE A LOS EDIFICIOS DENTRO DEL OBJETO MAPA


    # METODO PARA CALCULAR LA HEURISTICA - UTILIZA LA DISTANCIA MANHATTAN
    def heuristica(self, nodo, fin):
        return abs(nodo[0] - fin[0]) + abs(nodo[1] - fin[1])


    # METODO PARA CALCULAR LA RUTA MAS OPTIMA - UTILIZA EL ALGORITMO A-STAR
    def a_star(self):
        # SE CREA LA COLA DE PRIORIDAD
        open_list = []
        heapq.heappush(open_list, (0, self.inicio))

        # SE CREAN LOS DICCIONARIOS PARA IR REGISTRANDO EL COSTO Y EL PADRE DE CADA NODO
        g_score = {self.inicio: 0}
        padres = {self.inicio: None}

        # SE CREA UNA LISTA DE TUPLAS CON LAS DIRECCIONES
        direcciones = [(0,1), (0,-1), (1,0), (-1,0)]

        while open_list:
            # SE EXTRAE DE LA COLA EL PRIMER ELEMENTO Y LO GUARDAMOS COMO NODO_ACTUAL
            _, nodo_actual = heapq.heappop(open_list)

            # SI LLEGAMOS AL FIN, LAMAMOS AL METODO PARA RECONSTRUIR EL CAMINO
            if nodo_actual == self.fin:
                return self.reconstruir_camino(padres, self.fin) # SI LLEGAMOS AL FIN, LAMAMOS AL METODO PARA RECONSTRUIR EL CAMINO

            # SE RECORRE EN LA LISTA DE DIRECCIONES
            for dx, dy in direcciones:
                # SE DEFINE QUE VECINO VAMOS A EXPLORAR
                vecino = (nodo_actual[0] + dx, nodo_actual[1] + dy)
                fila, columna = vecino

                # VALIDA QUE EL VECINO SE ENCUENTRE DENTRO DEL MAPA
                if 0 <= fila < len(self.tablero) and 0 <= columna < len(self.tablero[0]):
                    # SI EL VECINO A EXPLORAR ES UN OBSTACULO NO TRANSITABLE, LO IGNORAMOS
                    if self.tablero[fila][columna] in [self.ZONAS_BLOQ, self.EDIFICIO]: 
                        continue
                    
                    # CALCULAMOS EL COSTO ACUMULADO DESDE EL INICIO HASTA EL VECINO A EXPLORAR
                    nuevo_g = g_score[nodo_actual] + self.pesos.get(self.tablero[fila][columna], 1)

                    # SI EL VECINO NO ESTA EN EL DICCIONARIO DE COSTOS O EL NUEVO COSTO CALCULADO ES MENOR AL YA EXISTENTE EN EL DICCIONARIO
                    if vecino not in g_score or nuevo_g < g_score[vecino]:
                        padres[vecino] = nodo_actual # AGREGAMOS AL DICCIONARIO EL PADRE DEL VECINO
                        g_score[vecino] = nuevo_g # AGREGAMOS AL DICCIONARIO EL NUEVO COSTO CALCULADO
                        f_score = nuevo_g + self.heuristica(vecino, self.fin) # SE CALCULA F_SCORE (f = g + h)
                        heapq.heappush(open_list, (f_score, vecino)) # SE AGREGA A LA COLA F_SCORE Y EL NODO VECINO

        # SE RETORNA NONE EN CASO DE NO ENCONTRAR UNA RUTA
        return None 


    # METODO QUE DEVUELVE LA LISTA DE LOS NODOS DEL CAMINO 
    def reconstruir_camino(self, padres, nodo):
        camino = []
        while nodo is not None:
            camino.append(nodo)
            nodo = padres[nodo]
        return camino[::-1] # INVIERTE LA LISTA PARA QUE SEA DE INICIO A FIN
    


# ----- PROGRAMA PRINCIPAL -----
filas = int(input("Ingrese la cantidad de filas: "))
columnas = int(input("Ingrese la cantidad de columnas: "))

mapa = Mapa(filas, columnas) # INSTANCIAMOS EL OBJETO mapa A PARTIR DE NUESTRA CLASE Mapa

# LLAMAMOS A TODOS NUESTROS METODOS DE LA CLASE MAPA 
mapa.crear_rutas_y_obs()
mapa.agregar_emojis()
mapa.agregar_inicio_y_fin()
mapa.agregar_zonas_bloq()
mapa.agregar_agua_random()

calculadora = Calculadora_de_ruta(mapa) # INSTANCIAMOS EL OBJETO calculadora A PARTIR DE NUESTRA CLASE Calculadora_de_ruta
camino = calculadora.a_star() # GUARDAMOS EN UNA VARIABLE LO QUE DEVUELVE EL METODO A_STAR

# SI EXISTE UN CAMINO
if camino:
    print("Camino encontrado:")
    mapa.marcar_camino(camino) # MARCAMOS EL CAMINO DENTRO DEL MAPA
    mapa.agregar_emojis() # IMPRIMIMOS EL MAPA CON EL CAMINO RECCORRIDO
else:
    print("No se encontró un camino")

# BUCLE PARA RECALCULAR LA RUTA
while True:
    opcion = input("\n¿Desea recalcular la ruta agregando nuevos obstáculos? (si/no): ")

    if opcion == "no":
        print("Fin del programa.")
        break

    elif opcion == "si":
        # AGREGA LAS NUEVAS ZONAS BLOQUEADAS
        mapa.agregar_zonas_bloq()
        # LIMPIA EL CAMINO RECORRIDO ANTERIORMENTE CONVIRTIENDOLO EN CAMINO LIBRE 
        mapa.limpiar_camino()

        # RECALCULA LA RUTA
        calculadora = Calculadora_de_ruta(mapa) # INSTANCIAMOS EL OBJETO calculadora A PARTIR DE NUESTRA CLASE Calculadora_de_ruta
        nuevo_camino = calculadora.a_star() # GUARDAMOS EN UNA VARIABLE LO QUE DEVUELVE EL METODO A_STAR

        # SI EXISTE UN NUEVO CAMINO
        if nuevo_camino:
            print("\nNueva ruta encontrada:")
            mapa.marcar_camino(nuevo_camino) # MARCAMOS EL NUEVO CAMINO DENTRO DEL MAPA
            mapa.agregar_emojis() # IMPRIMIMOS EL MAPA CON EL NUEVO CAMINO RECCORRIDO
        else:
            print("No se encontró un nuevo camino.")
    else:
        print("Respuesta inválida, escriba 'si' o 'no' ")

    


            
    
    

    