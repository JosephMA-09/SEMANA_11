"""Restaurante.

Administra las colecciones de productos, usuarios y ventas, y contiene
todas las reglas de negocio del sistema (búsquedas, registro, venta,
consultas). main.py NUNCA debe modificar estas colecciones directamente:
siempre debe pasar por los métodos de esta clase.
"""

from __future__ import annotations

from typing import List, Optional

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio


class Restaurante:
    """Servicio central que administra productos, usuarios y ventas."""

    def __init__(self, archivo_servicio: ArchivoServicio) -> None:
        self._archivo_servicio = archivo_servicio
        # Al iniciar, se recuperan las tres colecciones desde JSON.
        self._productos: List[Producto] = self._archivo_servicio.cargar_productos()
        self._usuarios: List[Usuario] = self._archivo_servicio.cargar_usuarios()
        self._ventas: List[Venta] = self._archivo_servicio.cargar_ventas()

    # ==================================================================
    # PRODUCTOS
    # ==================================================================
    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def listar_productos(self) -> List[Producto]:
        return list(self._productos)

    def registrar_producto(
        self, codigo: str, nombre: str, categoria: str, precio: float, stock: int
    ) -> bool:
        if self.buscar_producto(codigo) is not None:
            print("Ya existe un producto registrado con ese código.")
            return False
        try:
            producto = Producto(codigo, nombre, categoria, precio, stock)
        except ValueError as error:
            print(f"No se pudo registrar el producto: {error}")
            return False

        self._productos.append(producto)
        self._archivo_servicio.guardar_productos(self._productos)
        return True

    def actualizar_producto(
        self,
        codigo: str,
        nombre: Optional[str] = None,
        categoria: Optional[str] = None,
        precio: Optional[float] = None,
        stock: Optional[int] = None,
    ) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            print("No se encontró un producto con ese código.")
            return False

        try:
            # Cada asignación pasa por el @property.setter del modelo,
            # que es quien valida (no se repite la validación aquí).
            if nombre is not None:
                producto.nombre = nombre
            if categoria is not None:
                producto.categoria = categoria
            if precio is not None:
                producto.precio = precio
            if stock is not None:
                producto.stock = stock
        except ValueError as error:
            print(f"No se pudo actualizar el producto: {error}")
            return False

        self._archivo_servicio.guardar_productos(self._productos)
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            print("No se encontró un producto con ese código.")
            return False
        self._productos.remove(producto)
        self._archivo_servicio.guardar_productos(self._productos)
        return True

    # ==================================================================
    # USUARIOS
    # ==================================================================
    def buscar_usuario(self, identificacion: str) -> Optional[Usuario]:
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def listar_usuarios(self) -> List[Usuario]:
        return list(self._usuarios)

    def registrar_usuario(self, identificacion: str, nombre: str, correo: str = "") -> bool:
        if self.buscar_usuario(identificacion) is not None:
            print("Ya existe un usuario registrado con esa identificación.")
            return False
        try:
            usuario = Usuario(identificacion, nombre, correo)
        except ValueError as error:
            print(f"No se pudo registrar el usuario: {error}")
            return False

        self._usuarios.append(usuario)
        self._archivo_servicio.guardar_usuarios(self._usuarios)
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            print("No se encontró un usuario con esa identificación.")
            return False
        self._usuarios.remove(usuario)
        self._archivo_servicio.guardar_usuarios(self._usuarios)
        return True

    # ==================================================================
    # VENTAS (relación Usuario + Producto -> Venta)
    # ==================================================================
    def vender_producto(
        self, codigo_producto: str, identificacion_usuario: str, cantidad: int
    ) -> bool:
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None:
            print("La venta no se pudo registrar: el usuario no existe.")
            return False
        if producto is None:
            print("La venta no se pudo registrar: el producto no existe.")
            return False
        if cantidad <= 0:
            print("La venta no se pudo registrar: la cantidad debe ser mayor que cero.")
            return False
        if producto.stock < cantidad:
            print("La venta no se pudo registrar: no hay stock suficiente.")
            return False

        try:
            venta = Venta(usuario.identificacion, producto.codigo, cantidad)
            producto.vender(cantidad)
        except ValueError as error:
            print(f"La venta no se pudo registrar: {error}")
            return False

        # Una venta modifica dos colecciones: se agrega la Venta y se
        # actualiza el stock del Producto. Ambas deben persistirse.
        self._ventas.append(venta)
        self._archivo_servicio.guardar_ventas(self._ventas)
        self._archivo_servicio.guardar_productos(self._productos)
        return True

    def consultar_ventas_usuario(self, identificacion_usuario: str) -> List[Venta]:
        """Recorre y filtra la colección de ventas para un usuario específico."""
        ventas_usuario: List[Venta] = []
        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)
        return ventas_usuario

    def listar_ventas(self) -> List[Venta]:
        return list(self._ventas)
