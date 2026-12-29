from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_map import CtMap
from ooxml.models.ct_schema_2 import CtSchema2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMapInfo:
    class Meta:
        name = "CT_MapInfo"

    schema: list[CtSchema2] = field(
        default_factory=list,
        metadata={
            "name": "Schema",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    map: list[CtMap] = field(
        default_factory=list,
        metadata={
            "name": "Map",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    selection_namespaces: str = field(
        metadata={
            "name": "SelectionNamespaces",
            "type": "Attribute",
        }
    )
