from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_vol_topic import CtVolTopic

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtVolMain:
    class Meta:
        name = "CT_VolMain"

    tp: list[CtVolTopic] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    first: str = field(
        metadata={
            "type": "Attribute",
        }
    )
