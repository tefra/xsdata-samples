from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ole_object_3 import CtOleObject3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOleObjects:
    class Meta:
        name = "CT_OleObjects"

    ole_object: list[CtOleObject3] = field(
        default_factory=list,
        metadata={
            "name": "oleObject",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
