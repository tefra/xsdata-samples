from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_vol_topic_ref import CtVolTopicRef
from ooxml.models.st_vol_value_type import StVolValueType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtVolTopic:
    class Meta:
        name = "CT_VolTopic"

    v: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    stp: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    tr: list[CtVolTopicRef] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    t: StVolValueType = field(
        default=StVolValueType.N,
        metadata={
            "type": "Attribute",
        },
    )
