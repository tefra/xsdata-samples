from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.pricing_policy_enum_1 import PricingPolicyEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class PricingPolicyEnum2:
    class Meta:
        name = "_PricingPolicyEnum"

    value: PricingPolicyEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
