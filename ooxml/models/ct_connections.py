from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_connection_2 import CtConnection2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtConnections:
    class Meta:
        name = "CT_Connections"

    connection: list[CtConnection2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
