from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


class StVectorBaseType(StrEnum):
    VARIANT = "variant"
    I1 = "i1"
    I2 = "i2"
    I4 = "i4"
    I8 = "i8"
    UI1 = "ui1"
    UI2 = "ui2"
    UI4 = "ui4"
    UI8 = "ui8"
    R4 = "r4"
    R8 = "r8"
    LPSTR = "lpstr"
    LPWSTR = "lpwstr"
    BSTR = "bstr"
    DATE = "date"
    FILETIME = "filetime"
    BOOL = "bool"
    CY = "cy"
    ERROR = "error"
    CLSID = "clsid"
