from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_scale import CtColorScale
from ooxml.models.ct_data_bar import CtDataBar
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_icon_set import CtIconSet
from ooxml.models.st_cf_type import StCfType
from ooxml.models.st_conditional_formatting_operator import (
    StConditionalFormattingOperator,
)
from ooxml.models.st_time_period import StTimePeriod

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCfRule:
    class Meta:
        name = "CT_CfRule"

    formula: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "max_occurs": 3,
        },
    )
    color_scale: CtColorScale | None = field(
        default=None,
        metadata={
            "name": "colorScale",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    data_bar: CtDataBar | None = field(
        default=None,
        metadata={
            "name": "dataBar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    icon_set: CtIconSet | None = field(
        default=None,
        metadata={
            "name": "iconSet",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    type_value: StCfType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    dxf_id: int | None = field(
        default=None,
        metadata={
            "name": "dxfId",
            "type": "Attribute",
        },
    )
    priority: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    stop_if_true: bool = field(
        default=False,
        metadata={
            "name": "stopIfTrue",
            "type": "Attribute",
        },
    )
    above_average: bool = field(
        default=True,
        metadata={
            "name": "aboveAverage",
            "type": "Attribute",
        },
    )
    percent: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    bottom: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    operator: StConditionalFormattingOperator | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    text: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    time_period: StTimePeriod | None = field(
        default=None,
        metadata={
            "name": "timePeriod",
            "type": "Attribute",
        },
    )
    rank: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    std_dev: int | None = field(
        default=None,
        metadata={
            "name": "stdDev",
            "type": "Attribute",
        },
    )
    equal_average: bool = field(
        default=False,
        metadata={
            "name": "equalAverage",
            "type": "Attribute",
        },
    )
