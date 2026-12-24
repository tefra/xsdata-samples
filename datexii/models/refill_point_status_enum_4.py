from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.refill_point_status_enum_2 import RefillPointStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class RefillPointStatusEnum4:
    class Meta:
        name = "_RefillPointStatusEnum"

    value: RefillPointStatusEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
