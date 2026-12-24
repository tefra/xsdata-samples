from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.adrtunnel_category_type_enum_1 import (
    ADRTunnelCategoryTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ADRTunnelCategoryTypeEnum2:
    class Meta:
        name = "_ADRTunnelCategoryTypeEnum"

    value: ADRTunnelCategoryTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
