from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.refill_point_status_enum_1 import RefillPointStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class RefillPointStatusEnum3:
    class Meta:
        name = "_RefillPointStatusEnum"

    value: RefillPointStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
