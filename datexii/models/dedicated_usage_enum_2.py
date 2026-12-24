from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dedicated_usage_enum_1 import DedicatedUsageEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class DedicatedUsageEnum2:
    class Meta:
        name = "_DedicatedUsageEnum"

    value: DedicatedUsageEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
