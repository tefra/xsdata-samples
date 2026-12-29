from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cfvo import CtCfvo
from ooxml.models.st_icon_set_type import StIconSetType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtIconSet:
    class Meta:
        name = "CT_IconSet"

    cfvo: list[CtCfvo] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 2,
        },
    )
    icon_set: StIconSetType = field(
        default=StIconSetType.VALUE_3_TRAFFIC_LIGHTS1,
        metadata={
            "name": "iconSet",
            "type": "Attribute",
        },
    )
    show_value: bool = field(
        default=True,
        metadata={
            "name": "showValue",
            "type": "Attribute",
        },
    )
    percent: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    reverse: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
