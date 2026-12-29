from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_page_field import CtPageField

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPageFields:
    class Meta:
        name = "CT_PageFields"

    page_field: list[CtPageField] = field(
        default_factory=list,
        metadata={
            "name": "pageField",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
