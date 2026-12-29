from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ole_items import CtOleItems

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOleLink:
    class Meta:
        name = "CT_OleLink"

    ole_items: CtOleItems | None = field(
        default=None,
        metadata={
            "name": "oleItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    prog_id: str = field(
        metadata={
            "name": "progId",
            "type": "Attribute",
        }
    )
