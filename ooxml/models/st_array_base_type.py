from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


class StArrayBaseType(StrEnum):
    VARIANT = "variant"
    I1 = "i1"
    I2 = "i2"
    I4 = "i4"
    INT = "int"
    UI1 = "ui1"
    UI2 = "ui2"
    UI4 = "ui4"
    UINT = "uint"
    R4 = "r4"
    R8 = "r8"
    DECIMAL = "decimal"
    BSTR = "bstr"
    DATE = "date"
    BOOL = "bool"
    CY = "cy"
    ERROR = "error"
