from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.fault_severity_enum_1 import FaultSeverityEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class FaultSeverityEnum2:
    class Meta:
        name = "_FaultSeverityEnum"

    value: FaultSeverityEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
