from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.fault_impact_on_data_enum_1 import FaultImpactOnDataEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class FaultImpactOnDataEnum2:
    class Meta:
        name = "_FaultImpactOnDataEnum"

    value: FaultImpactOnDataEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
