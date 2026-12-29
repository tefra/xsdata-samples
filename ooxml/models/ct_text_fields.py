from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_text_field_2 import CtTextField2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTextFields:
    class Meta:
        name = "CT_TextFields"

    text_field: list[CtTextField2] = field(
        default_factory=list,
        metadata={
            "name": "textField",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
