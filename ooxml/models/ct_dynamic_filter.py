from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.st_dynamic_filter_type import StDynamicFilterType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDynamicFilter:
    class Meta:
        name = "CT_DynamicFilter"

    type_value: StDynamicFilterType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    val: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    val_iso: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "valIso",
            "type": "Attribute",
        },
    )
    max_val: float | None = field(
        default=None,
        metadata={
            "name": "maxVal",
            "type": "Attribute",
        },
    )
    max_val_iso: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "maxValIso",
            "type": "Attribute",
        },
    )
