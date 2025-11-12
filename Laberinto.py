import sys

# Python tiene un límite de recursión para proteger la memoria.
# Para laberintos muy grandes o complejos, podría ser necesario aumentarlo.
sys.setrecursionlimit(2000) 

class Laberinto:
    def __init__(self, filename):
        """
        Lee y carga el laberinto desde el archivo de texto.
        """
        try:
            with open(filename, 'r') as f:
                # Leer dimensiones del archivo 
                self.filas = int(f.readline().strip()) # 
                self.columnas = int(f.readline().strip()) # 
                
                self.laberinto = []
                self.start = None
                self.end = None

                # Leer la matriz del laberinto 
                for r in range(self.filas):
                    # Lee la línea, quita espacios y divide por la coma 
                    linea = f.readline().strip().split(',') 
                    fila_actual = []
                    for c in range(self.columnas):
                        celda = linea[c]
                        # Según la solicitud: E = Entrada, S = Salida 
                        if celda == 'E': 
                            self.start = (r, c)
                        elif celda == 'S': 
                            self.end = (r, c)
                        fila_actual.append(celda)
                    self.laberinto.append(fila_actual)

                # Validar que se encontraron inicio y fin
                if self.start is None or self.end is None:
                    raise ValueError("No se encontró la 'E' (Entrada) o la 'S' (Salida) en el archivo.")

                # Esta lista de Python se usará como la Pila de solución
                self.solucion_pila = [] 
                
                # Matriz para marcar celdas visitadas y evitar ciclos
                self.visitado = [[False for _ in range(self.columnas)] for _ in range(self.filas)]

        except FileNotFoundError:
            print(f"Error: El archivo '{filename}' no fue encontrado.")
            sys.exit(1)
        except Exception as e:
            print(f"Error al leer el archivo: {e}")
            sys.exit(1)

    def _es_valido(self, fila, col):
        """
        Verifica si un movimiento a (fila, col) es válido.
        """
        # 1. Verificar que esté dentro de los límites del laberinto
        if not (0 <= fila < self.filas and 0 <= col < self.columnas):
            return False
        
        # 2. Verificar que no sea una pared ('1') 
        if self.laberinto[fila][col] == '1':
            return False
            
        # 3. Verificar que no haya sido visitado antes
        if self.visitado[fila][col]:
            return False
            
        # Si pasa todo, es un pasillo ('0'), la Salida ('S') o la Entrada ('E') no visitado
        return True

    def _buscar(self, fila, col):
        """
        Función recursiva de Backtracking (DFS).
        """
        # --- Caso Base: Movimiento Inválido ---
        # Si la celda no es válida (pared, fuera de límites, o visitada),
        # esta ruta no funciona.
        if not self._es_valido(fila, col):
            return False
            
        # --- Procesar Movimiento Válido ---
        
        # 1. Marcar la celda actual como visitada
        self.visitado[fila][col] = True
        
        # 2. PUSH: Agregar la celda actual a nuestra pila de solución
        self.solucion_pila.append((fila, col))

        # --- Caso Base: Solución Encontrada ---
        # Si la celda actual es la salida ('S'), hemos terminado.
        if (fila, col) == self.end:
            return True # ¡Éxito!

        # --- Paso Recursivo (Exploración) ---
        # Intentamos movernos en las 4 direcciones (Abajo, Derecha, Arriba, Izquierda)
        
        if self._buscar(fila + 1, col): # Abajo
            return True
        if self._buscar(fila, col + 1): # Derecha
            return True
        if self._buscar(fila - 1, col): # Arriba
            return True
        if self._buscar(fila, col - 1): # Izquierda
            return True

        # --- Backtrack (Vuelta Atrás) ---
        # Si llegamos aquí, significa que ninguna de las 4 direcciones 
        # nos llevó a la solución (es un callejón sin salida).
        
        # 3. POP: Quitamos la celda actual de la pila de solución
        self.solucion_pila.pop()
        
        # Retornamos False para indicarle a la llamada anterior que este camino falló.
        return False

    def resolver_y_mostrar(self):
        """
        Método principal para iniciar la búsqueda y mostrar el resultado.
        """
        # Según el archivo, 'E' está en (19, 15) y 'S' en (11, 0)
        print(f"Buscando ruta desde {self.start} (E) hasta {self.end} (S)...")
        print("---")
        
        # Iniciar la búsqueda recursiva desde la celda de inicio
        if self._buscar(self.start[0], self.start[1]):
            print("¡Ruta de Solución Encontrada!")
            print("La ruta (en formato (fila, columna)) guardada en la pila es:")
            
            # Imprimir la pila de solución
            for i, paso in enumerate(self.solucion_pila):
                print(f"  Paso {i}: {paso}")
        else:
            print("No se encontró una ruta de solución.")

# --- Bloque Principal de Ejecución ---
if __name__ == "__main__":
    # Nombre del archivo de entrada
    archivo_laberinto = "entrada.txt"
    
    # 1. Crear la instancia del laberinto (lee el archivo)
    mi_laberinto = Laberinto(archivo_laberinto)
    
    # 2. Resolver y mostrar los resultados
    mi_laberinto.resolver_y_mostrar()