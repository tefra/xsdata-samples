from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/sharedTypes"
)


class StTrueFalseBlank(StrEnum):
    T = "t"
    F = "f"
    TRUE = "true"
    FALSE = "false"
    VALUE = ""
    TRUE_1 = "True"
    FALSE_1 = "False"
