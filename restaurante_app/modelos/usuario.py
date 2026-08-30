"""Modelo Usuario.

Representa a la persona registrada que puede realizar una compra.
Usa @property para validar nombre y correo cada vez que se asignan.
"""

from __future__ import annotations

from typing import Any, Dict


class Usuario:
    """Representa a un usuario registrado del restaurante."""

    def __init__(self, identificacion: str, nombre: str, correo: str = "") -> None:
        if not str(identificacion).strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")

        self._identificacion: str = str(identificacion).strip()
        # Estas asignaciones pasan por los setters de abajo, que validan.
        self.nombre = nombre
        self.correo = correo

    # ------------------------------------------------------------------
    # identificacion: de solo lectura, identifica al usuario de forma
    # única y no debe poder cambiarse una vez creado.
    # ------------------------------------------------------------------
    @property
    def identificacion(self) -> str:
        return self._identificacion

    # ------------------------------------------------------------------
    # nombre
    # ------------------------------------------------------------------
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not str(valor).strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
        self._nombre = str(valor).strip()

    # ------------------------------------------------------------------
    # correo (opcional)
    # ------------------------------------------------------------------
    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        self._correo = str(valor).strip()

    def to_dict(self) -> Dict[str, Any]:
        """Convierte el usuario en un diccionario compatible con JSON."""
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Usuario":
        """Reconstruye un Usuario a partir de un diccionario leído de JSON."""
        return cls(
            identificacion=data["identificacion"],
            nombre=data["nombre"],
            correo=data.get("correo", ""),
        )

    def __str__(self) -> str:
        correo = f" - {self.correo}" if self.correo else ""
        return f"[{self.identificacion}] {self.nombre}{correo}"
