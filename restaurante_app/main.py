"""Punto de entrada de restaurante_app.

Coordina el menú por consola, solicita datos al usuario mediante input()
y delega toda la lógica al servicio Restaurante. Este archivo NUNCA
accede ni modifica directamente las colecciones internas del servicio.
"""

from __future__ import annotations

import os

from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante

RUTA_PRODUCTOS = os.path.join("datos", "productos.json")
RUTA_USUARIOS = os.path.join("datos", "usuarios.json")
RUTA_VENTAS = os.path.join("datos", "ventas.json")


def mostrar_menu() -> None:
    print("\n===== RESTAURANTE APP - Semana 11 =====")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Registrar usuario")
    print("6. Listar usuarios")
    print("7. Vender producto")
    print("8. Consultar ventas de un usuario")
    print("9. Listar todas las ventas")
    print("0. Salir")


def pedir_entero(mensaje: str) -> int:
    while True:
        valor = input(mensaje).strip()
        try:
            return int(valor)
        except ValueError:
            print("Debe ingresar un número entero válido.")


def pedir_flotante(mensaje: str) -> float:
    while True:
        valor = input(mensaje).strip()
        try:
            return float(valor)
        except ValueError:
            print("Debe ingresar un número válido.")


def registrar_producto(restaurante: Restaurante) -> None:
    codigo = input("Código del producto: ").strip()
    nombre = input("Nombre del producto: ").strip()
    categoria = input("Categoría: ").strip()
    precio = pedir_flotante("Precio: ")
    stock = pedir_entero("Stock inicial: ")
    if restaurante.registrar_producto(codigo, nombre, categoria, precio, stock):
        print("Producto registrado correctamente.")


def listar_productos(restaurante: Restaurante) -> None:
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    for producto in productos:
        print(producto)


def actualizar_producto(restaurante: Restaurante) -> None:
    codigo = input("Código del producto a actualizar: ").strip()
    nombre = input("Nuevo nombre (Enter para no cambiar): ").strip()
    categoria = input("Nueva categoría (Enter para no cambiar): ").strip()
    precio_texto = input("Nuevo precio (Enter para no cambiar): ").strip()
    stock_texto = input("Nuevo stock (Enter para no cambiar): ").strip()

    precio = None
    if precio_texto:
        try:
            precio = float(precio_texto)
        except ValueError:
            print("Precio inválido, no se modificará.")

    stock = None
    if stock_texto:
        try:
            stock = int(stock_texto)
        except ValueError:
            print("Stock inválido, no se modificará.")

    if restaurante.actualizar_producto(
        codigo,
        nombre or None,
        categoria or None,
        precio,
        stock,
    ):
        print("Producto actualizado correctamente.")


def eliminar_producto(restaurante: Restaurante) -> None:
    codigo = input("Código del producto a eliminar: ").strip()
    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")


def registrar_usuario(restaurante: Restaurante) -> None:
    identificacion = input("Identificación del usuario: ").strip()
    nombre = input("Nombre del usuario: ").strip()
    correo = input("Correo (opcional): ").strip()
    if restaurante.registrar_usuario(identificacion, nombre, correo):
        print("Usuario registrado correctamente.")


def listar_usuarios(restaurante: Restaurante) -> None:
    usuarios = restaurante.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
        return
    for usuario in usuarios:
        print(usuario)


def vender_producto(restaurante: Restaurante) -> None:
    identificacion_usuario = input("Identificación del usuario: ").strip()
    codigo_producto = input("Código del producto: ").strip()
    cantidad = pedir_entero("Cantidad a vender: ")
    if restaurante.vender_producto(codigo_producto, identificacion_usuario, cantidad):
        print("Venta registrada correctamente.")


def consultar_ventas_usuario(restaurante: Restaurante) -> None:
    identificacion_usuario = input("Identificación del usuario: ").strip()
    ventas = restaurante.consultar_ventas_usuario(identificacion_usuario)
    if not ventas:
        print("Este usuario no tiene ventas registradas.")
        return
    for venta in ventas:
        producto = restaurante.buscar_producto(venta.producto_codigo)
        nombre_producto = producto.nombre if producto else "Producto no encontrado"
        print(
            f"Producto: {venta.producto_codigo} ({nombre_producto}) "
            f"- Cantidad: {venta.cantidad} - Fecha: {venta.fecha}"
        )


def listar_ventas(restaurante: Restaurante) -> None:
    ventas = restaurante.listar_ventas()
    if not ventas:
        print("No hay ventas registradas.")
        return
    for venta in ventas:
        print(venta)


def main() -> None:
    archivo_servicio = ArchivoServicio(RUTA_PRODUCTOS, RUTA_USUARIOS, RUTA_VENTAS)
    restaurante = Restaurante(archivo_servicio)

    acciones = {
        "1": lambda: registrar_producto(restaurante),
        "2": lambda: listar_productos(restaurante),
        "3": lambda: actualizar_producto(restaurante),
        "4": lambda: eliminar_producto(restaurante),
        "5": lambda: registrar_usuario(restaurante),
        "6": lambda: listar_usuarios(restaurante),
        "7": lambda: vender_producto(restaurante),
        "8": lambda: consultar_ventas_usuario(restaurante),
        "9": lambda: listar_ventas(restaurante),
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Saliendo del programa. ¡Hasta pronto!")
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("Opción no válida. Intente nuevamente.")
            continue
        accion()


if __name__ == "__main__":
    main()
