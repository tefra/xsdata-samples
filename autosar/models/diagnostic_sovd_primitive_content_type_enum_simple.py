from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticSovdPrimitiveContentTypeEnumSimple(StrEnum):
    """
    :cvar BOOLEAN: The primitive content represents a boolean value.
    :cvar FLOAT_32: The primitive content represents a 32 bit floating-
        point number.
    :cvar FLOAT_64: The primitive content represents a 64 bit floating-
        point number.
    :cvar INTEGER_32: The primitive content represents a 32 bit integer
        value.
    :cvar INTEGER_64: The primitive content represents a 64 bit integer
        number.
    :cvar STRING: The primitive content represents a string.
    """

    BOOLEAN = "BOOLEAN"
    FLOAT_32 = "FLOAT-32"
    FLOAT_64 = "FLOAT-64"
    INTEGER_32 = "INTEGER-32"
    INTEGER_64 = "INTEGER-64"
    STRING = "STRING"
