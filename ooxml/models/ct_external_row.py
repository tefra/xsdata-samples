from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_external_cell import CtExternalCell

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalRow:
    class Meta:
        name = "CT_ExternalRow"

    cell: list[CtExternalCell] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    r: int = field(
        metadata={
            "type": "Attribute",
        }
    )
