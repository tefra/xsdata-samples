from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ArraySizeSemanticsEnumSimple(StrEnum):
    """
    :cvar FIXED_SIZE: This means that the array object will always have
        a fixed number of elements.
    :cvar VARIABLE_SIZE: This implies that the actual number of elements
        in the array object might vary at run-time. The configured size
        represents the maximum number of elements in the array object.
    """

    FIXED_SIZE = "FIXED-SIZE"
    VARIABLE_SIZE = "VARIABLE-SIZE"
