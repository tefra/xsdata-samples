from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tlchart_subelement_type import StTlchartSubelementType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTloleChartTargetElement:
    class Meta:
        name = "CT_TLOleChartTargetElement"

    type_value: StTlchartSubelementType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    lvl: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
