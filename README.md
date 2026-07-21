# 🚘 Código Heredado: The Huddle

Versión orientada a objetos de un calculador de rutas sobre una grilla tipo ciudad, usando el algoritmo **A\* (A-Star)** para encontrar el camino más corto entre dos puntos, considerando obstáculos y zonas de mayor costo.

## 📋 Descripción

Este proyecto es una refactorización orientada a objetos de una calculadora de rutas previa, separando responsabilidades en dos clases:

- **`Mapa`**: se encarga de todo lo relacionado al tablero (crearlo, agregar edificios, agua, inicio, fin, zonas bloqueadas y visualizarlo con emojis).
- **`Calculadora_de_ruta`**: recibe un objeto `Mapa` y calcula la ruta más corta entre el inicio y el fin usando A*.

El programa:

1. Arma un tablero de calles (caminos cada 3 filas y columnas, simulando manzanas de edificios).
2. Pide al usuario coordenadas de **inicio** y **fin**.
3. Permite agregar **zonas bloqueadas** manualmente.
4. Agrega **agua** de forma aleatoria en un 15% de los caminos disponibles (representa zonas más costosas de atravesar, pero igual transitables).
5. Calcula la ruta más corta con A*, teniendo en cuenta que:
   - Los caminos normales cuestan `1`.
   - El agua cuesta `5`.
   - Los edificios y zonas bloqueadas son intransitables.
6. Permite **recalcular la ruta** las veces que se quiera, agregando nuevos obstáculos sin tener que reiniciar el programa.

### Simbología

| Símbolo | Significado |
|---------|-------------|
| 🚘 | Punto de inicio |
| ❎ | Punto final |
| ⬜ | Camino libre |
| 🏠 | Edificio (obstáculo fijo) |
| 💧 | Agua (transitable, mayor costo) |
| 🚧 | Zona bloqueada (agregada por el usuario) |
| 🔸 | Camino encontrado por A* |

## ⚙️ Requisitos

- Python 3
- No requiere librerías externas (usa solo `random` y `heapq`, incluidas en la instalación estándar de Python)

## 🚀 Cómo ejecutar

```bash
python calculadoraderutas.py
```

Durante la ejecución, el programa va a pedir:

- Cantidad de filas y columnas del tablero.
- Coordenada de inicio y de fin (en formato `fila,columna`).
- Si querés agregar zonas bloqueadas (respondiendo `si` o `no`, y luego la coordenada).
- Al finalizar el cálculo, si querés recalcular la ruta agregando nuevos obstáculos (`si` o `no`).

## 🧠 Detalles técnicos

- La clase `Mapa` encapsula el tablero como una lista de listas, usando constantes de clase (`CAMINO`, `EDIFICIO`, `AGUA`, `ZONAS_BLOQ`, `INICIO`, `FIN`, `RECORRIDO`) para representar cada tipo de celda.
- La clase `Calculadora_de_ruta` recibe un objeto `Mapa` y accede a sus atributos (tablero, inicio, fin) para ejecutar A* de forma independiente, lo que permite instanciar una nueva calculadora cada vez que se recalcula la ruta.
- La heurística usada en A* es la **distancia Manhattan** entre el nodo actual y el destino.
- El método `limpiar_camino` permite "resetear" el camino recorrido anteriormente antes de recalcular una nueva ruta, sin perder los obstáculos ya agregados.
- La validación de coordenadas (`validar_coordenadas`) actúa como una puerta de acceso controlada dentro de la clase `Mapa`, evitando que se ingresen coordenadas fuera de rango o sobre obstáculos ya existentes.
