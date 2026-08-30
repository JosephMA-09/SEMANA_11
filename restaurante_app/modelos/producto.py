"""Modelo Producto.

Representa cada producto del restaurante, incluyendo su stock disponible.
Usa @property para que la propia clase valide sus datos cada vez que se
asignan (nombre, categoria, precio, stock), en lugar de repetir esas
validaciones en el servicio o en main.py.
"""

from __future__ import annotations

from typing import Any, Dict


class Producto:
    """Representa un producto del restaurante y su stock disponible."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        stock: int = 0,
    ) -> None:
        if not str(codigo).strip():
            raise ValueError("El código del producto no puede estar vacío.")

        self._codigo: str = str(codigo).strip()
        # Estas asignaciones pasan por los setters de abajo, que validan.
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    # ------------------------------------------------------------------
    # codigo: de solo lectura (no tiene setter). El código identifica al
    # producto y no debe poder cambiarse una vez creado.
    # ------------------------------------------------------------------
    @property
    def codigo(self) -> str:
        return self._codigo

    # ------------------------------------------------------------------
    # nombre
    # ------------------------------------------------------------------
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not str(valor).strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = str(valor).strip()

    # ------------------------------------------------------------------
    # categoria
    # ------------------------------------------------------------------
    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        self._categoria = str(valor).strip()

    # ------------------------------------------------------------------
    # precio
    # ------------------------------------------------------------------
    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        if float(valor) < 0:
            raise ValueError("El precio del producto no puede ser negativo.")
        self._precio = float(valor)

    # ------------------------------------------------------------------
    # stock: aquí vive la regla "el stock nunca puede ser negativo".
    # Al estar en el setter, se aplica automáticamente sin importar desde
    # dónde se modifique el stock (vender, actualizar, etc.).
    # ------------------------------------------------------------------
    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, valor: int) -> None:
        if int(valor) < 0:
            raise ValueError("El stock del producto no puede ser negativo.")
        self._stock = int(valor)

    # ------------------------------------------------------------------
    # Comportamiento
    # ------------------------------------------------------------------
    def vender(self, cantidad: int) -> None:
        """Disminuye el stock del producto tras registrar una venta válida."""
        if cantidad <= 0:
            raise ValueError("La cantidad a vender debe ser mayor que cero.")
        if cantidad > self.stock:
            raise ValueError("No hay stock suficiente para realizar la venta.")
        self.stock -= cantidad  # pasa por el setter: valida que no quede negativo

    def to_dict(self) -> Dict[str, Any]:
        """Convierte el producto en un diccionario compatible con JSON."""
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio,
            "stock": self.stock,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Producto":
        """Reconstruye un Producto a partir de un diccionario leído de JSON."""
        return cls(
            codigo=data["codigo"],
            nombre=data["nombre"],
            categoria=data.get("categoria", ""),
            precio=data.get("precio", 0.0),
            stock=data.get("stock", 0),
        )

    def __str__(self) -> str:
        return (
            f"[{self.codigo}] {self.nombre} - {self.categoria} - "
            f"${self.precio:.2f} - Stock: {self.stock}"
        )
