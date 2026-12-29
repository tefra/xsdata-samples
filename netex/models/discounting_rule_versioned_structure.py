from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .pricing_rule_versioned_structure import PricingRuleVersionedStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DiscountingRuleVersionedStructure(PricingRuleVersionedStructure):
    """
    Type for DISCOUNTING RULE.

    Attributes:
        discount_as_percentage: Discount as a percentage of the full
            price.
        discount_as_value: Discount amount. i.e. Difference between full
            and discounted price.
        can_be_cumulative: Whether this discount can be used
            cumulatively with other discounts.
    """

    class Meta:
        name = "DiscountingRule_VersionedStructure"

    discount_as_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "DiscountAsPercentage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    discount_as_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "DiscountAsValue",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    can_be_cumulative: bool | None = field(
        default=None,
        metadata={
            "name": "CanBeCumulative",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
