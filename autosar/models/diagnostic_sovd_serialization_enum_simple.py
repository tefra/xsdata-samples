from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticSovdSerializationEnumSimple(StrEnum):
    """
    :cvar OBJECT: The content is serialized as an object.
    :cvar PLAIN: The content is serialized as a plain element.
    """

    OBJECT = "OBJECT"
    PLAIN = "PLAIN"
