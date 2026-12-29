from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tuple import CtTuple

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTuples:
    class Meta:
        name = "CT_Tuples"

    tpl: list[CtTuple] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    c: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
