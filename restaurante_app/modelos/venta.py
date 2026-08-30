"""Modelo Venta.

Representa la relación entre un Usuario y un Producto vendido. Una vez
creada, una Venta no debe modificarse: por eso sus campos se exponen
como propiedades de solo lectura (sin setters).
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, Optional


class Venta:
    """Representa una venta: qué usuario compró qué producto y en qué cantidad."""

    def __init__(
        self,
        usuario_id: str,
        producto_codigo: str,
        cantidad: int,
        fecha: Optional[str] = None,
    ) -> None:
        if not str(usuario_id).strip():
            raise ValueError("La venta debe estar asociada a un usuario válido.")
        if not str(producto_codigo).strip():
            raise ValueError("La venta debe estar asociada a un producto válido.")
        if int(cantidad) <= 0:
            raise ValueError("La cantidad vendida debe ser mayor que cero.")

        self._usuario_id: str = str(usuario_id).strip()
        self._producto_codigo: str = str(producto_codigo).strip()
        self._cantidad: int = int(cantidad)
        self._fecha: str = fecha or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @property
    def producto_codigo(self) -> str:
        return self._producto_codigo

    @property
    def cantidad(self) -> int:
        return self._cantidad

    @property
    def fecha(self) -> str:
        return self._fecha

    def to_dict(self) -> Dict[str, Any]:
        """Convierte la venta en un diccionario compatible con JSON."""
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
            "fecha": self.fecha,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Venta":
        """Reconstruye una Venta a partir de un diccionario leído de JSON."""
        return cls(
            usuario_id=data["usuario_id"],
            producto_codigo=data["producto_codigo"],
            cantidad=data["cantidad"],
            fecha=data.get("fecha"),
        )

    def __str__(self) -> str:
        return (
            f"Venta - Usuario: {self.usuario_id} | Producto: {self.producto_codigo} "
            f"| Cantidad: {self.cantidad} | Fecha: {self.fecha}"
        )
