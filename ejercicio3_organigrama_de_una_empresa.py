class ErrorBiblioteca(Exception):
    """Excepción personalizada para la biblioteca."""
    pass


class Nodo:
    def __init__(self, nombre, tipo, datos=None):
        self.nombre = nombre
        self.tipo = tipo  # biblioteca, sección, categoría, libro
        self.datos = datos or {}
        self.hijos = []

    def agregar_hijo(self, nodo):
        self.hijos.append(nodo)


class Biblioteca:
    def __init__(self):
        self.raiz = None

    # ---------------- VALIDACIONES ----------------
    def validar_texto(self, valor, campo):
        if not valor or str(valor).strip() == "":
            raise ValueError(f"{campo} es obligatorio.")

    def validar_numero(self, valor, campo):
        try:
            int(valor)
        except:
            raise ValueError(f"{campo} debe ser numérico.")

    def libro_existe(self, codigo):
        return self.buscar_libro(self.raiz, codigo) is not None

    # ---------------- BÚSQUEDA ----------------
    def buscar_nodo(self, nodo, nombre, tipo):
        if nodo.nombre == nombre and nodo.tipo == tipo:
            return nodo
        for hijo in nodo.hijos:
            res = self.buscar_nodo(hijo, nombre, tipo)
            if res:
                return res
        return None

    def buscar_libro(self, nodo, codigo):
        if nodo.tipo == "libro" and nodo.datos.get("codigo") == codigo:
            return nodo
        for hijo in nodo.hijos:
            res = self.buscar_libro(hijo, codigo)
            if res:
                return res
        return None

    # ---------------- CREAR ----------------
    def crear_biblioteca(self, nombre):
        try:
            self.validar_texto(nombre, "Nombre de biblioteca")

            if self.raiz:
                raise ErrorBiblioteca("Ya existe una biblioteca.")

            self.raiz = Nodo(nombre, "biblioteca")

        except ValueError as e:
            print("[ERROR VALIDACIÓN]", e)
        except ErrorBiblioteca as e:
            print("[ERROR]", e)
        else:
            print("Biblioteca creada correctamente.")
        finally:
            print("Operación finalizar crear biblioteca.\n")

    # ---------------- GESTIÓN ----------------
    def agregar_seccion(self, nombre):
        try:
            self.validar_texto(nombre, "Sección")

            if self.buscar_nodo(self.raiz, nombre, "seccion"):
                raise ErrorBiblioteca("Sección duplicada.")

            self.raiz.agregar_hijo(Nodo(nombre, "seccion"))

        except Exception as e:
            print("[ERROR]", e)
        else:
            print("Sección creada.")
        finally:
            print("Operación sección finalizada.\n")

    def agregar_categoria(self, seccion, nombre):
        try:
            self.validar_texto(nombre, "Categoría")

            nodo_seccion = self.buscar_nodo(self.raiz, seccion, "seccion")
            if not nodo_seccion:
                raise KeyError("Sección no existe.")

            if self.buscar_nodo(nodo_seccion, nombre, "categoria"):
                raise ErrorBiblioteca("Categoría duplicada.")

            nodo_seccion.agregar_hijo(Nodo(nombre, "categoria"))

        except KeyError as e:
            print("[ERROR KEY]", e)
        except Exception as e:
            print("[ERROR]", e)
        else:
            print("Categoría creada.")
        finally:
            print("Operación categoría finalizada.\n")

    def agregar_libro(self, seccion, categoria):
        try:
            codigo = input("Código: ")
            titulo = input("Título: ")
            autor = input("Autor: ")
            anio = input("Año: ")

            self.validar_texto(codigo, "Código")
            self.validar_texto(titulo, "Título")
            self.validar_texto(autor, "Autor")
            self.validar_numero(anio, "Año")

            if self.libro_existe(codigo):
                raise ErrorBiblioteca("Código de libro duplicado.")

            nodo_seccion = self.buscar_nodo(self.raiz, seccion, "seccion")
            if not nodo_seccion:
                raise KeyError("Sección no existe.")

            nodo_categoria = self.buscar_nodo(nodo_seccion, categoria, "categoria")
            if not nodo_categoria:
                raise KeyError("Categoría no existe.")

            libro = Nodo(
                titulo,
                "libro",
                {"codigo": codigo, "autor": autor, "anio": int(anio)}
            )

            nodo_categoria.agregar_hijo(libro)

        except ValueError as e:
            print("[ERROR VALUE]", e)
        except KeyError as e:
            print("[ERROR KEY]", e)
        except ErrorBiblioteca as e:
            print("[ERROR]", e)
        else:
            print("Libro agregado correctamente.")
        finally:
            print("Operación libro finalizada.\n")

    # ---------------- CONSULTAS ----------------
    def mostrar_arbol(self, nodo=None, nivel=0):
        if nodo is None:
            nodo = self.raiz

        if not nodo:
            print("No hay datos.")
            return

        print("  " * nivel + f"- {nodo.tipo.upper()}: {nodo.nombre}")
        for hijo in nodo.hijos:
            self.mostrar_arbol(hijo, nivel + 1)

    def mostrar_libros_categoria(self, categoria):
        try:
            def recorrer(nodo):
                if nodo.tipo == "categoria" and nodo.nombre == categoria:
                    return nodo
                for h in nodo.hijos:
                    r = recorrer(h)
                    if r:
                        return r
                return None

            nodo_categoria = recorrer(self.raiz)
            if not nodo_categoria:
                raise KeyError("Categoría no encontrada.")

            for h in nodo_categoria.hijos:
                if h.tipo == "libro":
                    print(f"Código: {h.datos['codigo']} | "
                          f"Título: {h.nombre} | "
                          f"Autor: {h.datos['autor']} | "
                          f"Año: {h.datos['anio']}")

        except KeyError as e:
            print("[ERROR]", e)
        finally:
            print("Consulta finalizada.\n")

    def contar_hojas(self, nodo=None):
        if nodo is None:
            nodo = self.raiz

        if not nodo.hijos:
            return 1
        total = 0
        for hijo in nodo.hijos:
            total += self.contar_hojas(hijo)
        return total

    def buscar_por_codigo(self, codigo):
        try:
            libro = self.buscar_libro(self.raiz, codigo)
            if not libro:
                raise KeyError("Libro no encontrado.")

            print("Libro encontrado:")
            print("Código:", libro.datos["codigo"])
            print("Título:", libro.nombre)
            print("Autor:", libro.datos["autor"])
            print("Año:", libro.datos["anio"])

        except KeyError as e:
            print("[ERROR]", e)
        finally:
            print("Búsqueda finalizada.\n")


# ---------------- MENÚ PRINCIPAL ----------------
def menu():
    biblio = Biblioteca()

    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Crear biblioteca")
        print("2. Gestionar secciones")
        print("3. Gestionar libros")
        print("4. Realizar consultas")
        print("5. Salir")

        try:
            op = int(input("Opción: "))
        except:
            print("Opción inválida.")
            continue
        finally:
            print("Procesando...\n")

        if op == 1:
            nombre = input("Nombre biblioteca: ")
            biblio.crear_biblioteca(nombre)

        elif op == 2:
            print("\n--- SUBMENÚ SECCIONES ---")
            print("1. Crear sección")
            print("2. Crear categoría")
            sub = input("Opción: ")

            if sub == "1":
                nombre = input("Nombre sección: ")
                biblio.agregar_seccion(nombre)

            elif sub == "2":
                sec = input("Sección: ")
                cat = input("Categoría: ")
                biblio.agregar_categoria(sec, cat)

        elif op == 3:
            print("\n--- SUBMENÚ LIBROS ---")
            sec = input("Sección: ")
            cat = input("Categoría: ")
            biblio.agregar_libro(sec, cat)

        elif op == 4:
            print("\n--- CONSULTAS ---")
            print("1. Mostrar árbol completo")
            print("2. Mostrar libros de categoría")
            print("3. Contar hojas")
            print("4. Buscar libro por código")
            print("5. Regresar")

            sub = input("Opción: ")

            if sub == "1":
                biblio.mostrar_arbol()

            elif sub == "2":
                cat = input("Categoría: ")
                biblio.mostrar_libros_categoria(cat)

            elif sub == "3":
                print("Hojas:", biblio.contar_hojas())

            elif sub == "4":
                cod = input("Código: ")
                biblio.buscar_por_codigo(cod)

        elif op == 5:
            print("Saliendo...")
            break

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    menu()