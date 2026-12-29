from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dde_items import CtDdeItems

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDdeLink:
    class Meta:
        name = "CT_DdeLink"

    dde_items: CtDdeItems | None = field(
        default=None,
        metadata={
            "name": "ddeItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    dde_service: str = field(
        metadata={
            "name": "ddeService",
            "type": "Attribute",
        }
    )
    dde_topic: str = field(
        metadata={
            "name": "ddeTopic",
            "type": "Attribute",
        }
    )
