from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.st_group_by import StGroupBy

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRangePr:
    class Meta:
        name = "CT_RangePr"

    auto_start: bool = field(
        default=True,
        metadata={
            "name": "autoStart",
            "type": "Attribute",
        },
    )
    auto_end: bool = field(
        default=True,
        metadata={
            "name": "autoEnd",
            "type": "Attribute",
        },
    )
    group_by: StGroupBy = field(
        default=StGroupBy.RANGE,
        metadata={
            "name": "groupBy",
            "type": "Attribute",
        },
    )
    start_num: float | None = field(
        default=None,
        metadata={
            "name": "startNum",
            "type": "Attribute",
        },
    )
    end_num: float | None = field(
        default=None,
        metadata={
            "name": "endNum",
            "type": "Attribute",
        },
    )
    start_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "startDate",
            "type": "Attribute",
        },
    )
    end_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "endDate",
            "type": "Attribute",
        },
    )
    group_interval: float = field(
        default=1.0,
        metadata={
            "name": "groupInterval",
            "type": "Attribute",
        },
    )
