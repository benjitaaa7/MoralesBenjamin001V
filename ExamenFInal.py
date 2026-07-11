def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")


def unidades_categoria(categoria, d_prendas, d_bodega):
    total = 0
    for codigo, datos in d_prendas.items():
        if datos[1].lower() == categoria.lower():
            total += d_bodega[codigo][1]
    print(f"El total de unidades disponibles es: {total}")


def busqueda_precio(p_min, p_max, d_prendas, d_bodega):
    encontrados = []
    for codigo, datos in d_bodega.items():
        precio = datos[0]
        unidades = datos[1]
        if p_min <= precio <= p_max and unidades != 0:
            nombre = d_prendas[codigo][0]
            encontrados.append(f"{nombre}--{codigo}")
    encontrados.sort()
    if len(encontrados) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print(f"Las prendas encontradas son: {encontrados}")


def buscar_codigo(codigo, d_prendas):
    for clave in d_prendas:
        if clave.lower() == codigo.lower():
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, d_prendas, d_bodega):
    if buscar_codigo(codigo, d_prendas):
        for clave in d_bodega:
            if clave.lower() == codigo.lower():
                d_bodega[clave][0] = nuevo_precio
                return True
    return False


def eliminar_prenda(codigo, d_prendas, d_bodega):
    if buscar_codigo(codigo, d_prendas):
        for clave in list(d_prendas):
            if clave.lower() == codigo.lower():
                del d_prendas[clave]
                del d_bodega[clave]
                return True
    return False


def validar_no_vacio(dato):
    return dato.strip() != ""


def validar_es_unisex(dato):
    return dato.lower() in ("s", "n")


def validar_precio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False


def validar_unidades(unidades):
    try:
        return int(unidades) >= 0
    except ValueError:
        return False


def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, d_prendas, d_bodega):
    if buscar_codigo(codigo, d_prendas):
        return False
    d_prendas[codigo] = [nombre, categoria, talla, color, material, es_unisex]
    d_bodega[codigo] = [precio, unidades]
    return True


def main():
    prendas = {
        'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False],
    }

    bodega = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2],
    }

    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de prendas por rango de precio")
        print("3. Actualizar precio de prenda")
        print("4. Agregar prenda")
        print("5. Eliminar prenda")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(categoria, prendas, bodega)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Debe ingresar valores enteros")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, prendas, bodega)

        elif opcion == 3:
            repetir = "s"
            while repetir.lower() == "s":
                codigo = input("Ingrese codigo de la prenda: ")
                nuevo_precio = input("Ingrese nuevo precio: ")
                if validar_precio(nuevo_precio):
                    resultado = actualizar_precio(codigo, int(nuevo_precio), prendas, bodega)
                    if resultado:
                        print("Precio actualizado")
                    else:
                        print("El codigo no existe")
                else:
                    print("El precio debe ser un número entero mayor que cero")
                repetir = input("¿Desea actualizar otro precio (s/n)?: ")

        elif opcion == 4:
            codigo = input("Ingrese codigo de la prenda: ")
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoria: ")
            talla = input("Ingrese talla: ")
            color = input("Ingrese color: ")
            material = input("Ingrese material: ")
            es_unisex = input("¿Es unisex? (s/n): ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")

            if not validar_no_vacio(codigo) or buscar_codigo(codigo, prendas):
                print("El codigo ya existe")
            elif not validar_no_vacio(nombre):
                print("El nombre no puede estar vacío")
            elif not validar_no_vacio(categoria):
                print("La categoria no puede estar vacia")
            elif not validar_no_vacio(talla):
                print("La talla no puede estar vacia")
            elif not validar_no_vacio(color):
                print("El color no puede estar vacio")
            elif not validar_no_vacio(material):
                print("El material no puede estar vacio")
            elif not validar_es_unisex(es_unisex):
                print("Debe ingresar 's' o 'n'")
            elif not validar_precio(precio):
                print("El precio debe ser un numero entero mayor que cero")
            elif not validar_unidades(unidades):
                print("Las unidades deben ser un numero entero mayor o igual a cero")
            else:
                unisex_bool = es_unisex.lower() == "s"
                resultado = agregar_prenda(codigo, nombre, categoria, talla, color, material,
                                            unisex_bool, int(precio), int(unidades), prendas, bodega)
                if resultado:
                    print("Prenda agregada")
                else:
                    print("El codigo ya existe")

        elif opcion == 5:
            codigo = input("Ingrese codigo de la prenda: ")
            resultado = eliminar_prenda(codigo, prendas, bodega)
            if resultado:
                print("Prenda eliminada")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()