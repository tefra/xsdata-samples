from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rate_policy_enum_1 import RatePolicyEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class RatePolicyEnum2:
    class Meta:
        name = "_RatePolicyEnum"

    value: RatePolicyEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
