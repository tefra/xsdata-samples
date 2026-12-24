from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.fault_urgency_enum_1 import FaultUrgencyEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class FaultUrgencyEnum2:
    class Meta:
        name = "_FaultUrgencyEnum"

    value: FaultUrgencyEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
