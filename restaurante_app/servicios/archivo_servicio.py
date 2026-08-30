"""ArchivoServicio.

Centraliza la lectura y escritura de productos.json, usuarios.json y
ventas.json. Es el único módulo responsable de convertir objetos a
diccionarios (para guardar) y diccionarios a objetos (al cargar).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class ArchivoServicio:
    """Encargado exclusivo de cargar y guardar productos, usuarios y ventas."""

    def __init__(self, ruta_productos: str, ruta_usuarios: str, ruta_ventas: str) -> None:
        self.ruta_productos = Path(ruta_productos)
        self.ruta_usuarios = Path(ruta_usuarios)
        self.ruta_ventas = Path(ruta_ventas)

        # Aseguramos que la carpeta 'datos/' exista antes de leer o escribir.
        for ruta in (self.ruta_productos, self.ruta_usuarios, self.ruta_ventas):
            ruta.parent.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Utilitarios genéricos de bajo nivel (trabajan con listas de dict)
    # ------------------------------------------------------------------
    def _leer_lista(self, ruta: Path) -> List[Dict[str, Any]]:
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                contenido = json.load(archivo)
        except FileNotFoundError:
            # Si el archivo aún no existe, la aplicación inicia con una
            # colección vacía en lugar de fallar.
            return []
        except json.JSONDecodeError:
            print(
                f"Aviso: el archivo '{ruta}' tiene contenido JSON inválido. "
                "Se iniciará con una colección vacía."
            )
            return []
        except PermissionError:
            print(
                f"Aviso: no hay permisos de lectura sobre '{ruta}'. "
                "Se iniciará con una colección vacía."
            )
            return []

        if not isinstance(contenido, list):
            print(f"Aviso: el archivo '{ruta}' no contiene una lista JSON válida.")
            return []
        return contenido

    def _escribir_lista(self, ruta: Path, datos: List[Dict[str, Any]]) -> None:
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
        except PermissionError:
            print(f"Error: no hay permisos de escritura sobre '{ruta}'. No se guardaron los cambios.")

    # ------------------------------------------------------------------
    # Productos
    # ------------------------------------------------------------------
    def cargar_productos(self) -> List[Producto]:
        productos: List[Producto] = []
        for item in self._leer_lista(self.ruta_productos):
            try:
                productos.append(Producto.from_dict(item))
            except (KeyError, ValueError) as error:
                print(f"Aviso: se omitió un producto inválido en productos.json ({error}).")
        return productos

    def guardar_productos(self, productos: List[Producto]) -> None:
        self._escribir_lista(self.ruta_productos, [p.to_dict() for p in productos])

    # ------------------------------------------------------------------
    # Usuarios
    # ------------------------------------------------------------------
    def cargar_usuarios(self) -> List[Usuario]:
        usuarios: List[Usuario] = []
        for item in self._leer_lista(self.ruta_usuarios):
            try:
                usuarios.append(Usuario.from_dict(item))
            except (KeyError, ValueError) as error:
                print(f"Aviso: se omitió un usuario inválido en usuarios.json ({error}).")
        return usuarios

    def guardar_usuarios(self, usuarios: List[Usuario]) -> None:
        self._escribir_lista(self.ruta_usuarios, [u.to_dict() for u in usuarios])

    # ------------------------------------------------------------------
    # Ventas
    # ------------------------------------------------------------------
    def cargar_ventas(self) -> List[Venta]:
        ventas: List[Venta] = []
        for item in self._leer_lista(self.ruta_ventas):
            try:
                ventas.append(Venta.from_dict(item))
            except (KeyError, ValueError) as error:
                print(f"Aviso: se omitió una venta inválida en ventas.json ({error}).")
        return ventas

    def guardar_ventas(self, ventas: List[Venta]) -> None:
        self._escribir_lista(self.ruta_ventas, [v.to_dict() for v in ventas])
