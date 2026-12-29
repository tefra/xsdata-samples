from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .discounting_rule_versioned_structure import (
    DiscountingRuleVersionedStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LimitingRuleVersionedStructure(DiscountingRuleVersionedStructure):
    """
    Type for LIMITING RULE.

    Attributes:
        minimum_price: Maximum price at which to cap discounted fare.
        minimum_price_as_percentage: Minimum price as percentage of
            whole price.
        minimum_price_as_multiple: Minimum price as a number of single
            flat fares.
        maximum_price: Minimum amount at which to cap discounted fare.
        maximum_price_as_percentage: Maximum price as percentage of
            whole price.
        maximum_price_as_multiple: Maximum price as a number of single
            flat fares.
        minimum_limit_price_as_percentage: Minimum Limit as percentage
            of whole price.
        minimum_limit_price: Limiting amount below which resulting fare
            may not be sold.
        maximum_limit_price_as_percentage: Maximum Limit as percentage
            of whole price.
        maximum_limit_price: Limiting amount above which resulting fare
            may not be sold.
    """

    class Meta:
        name = "LimitingRule_VersionedStructure"

    minimum_price: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumPrice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_price_as_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumPriceAsPercentage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_price_as_multiple: int | None = field(
        default=None,
        metadata={
            "name": "MinimumPriceAsMultiple",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_price: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumPrice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_price_as_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumPriceAsPercentage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_price_as_multiple: int | None = field(
        default=None,
        metadata={
            "name": "MaximumPriceAsMultiple",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_limit_price_as_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumLimitPriceAsPercentage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_limit_price: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumLimitPrice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_limit_price_as_percentage: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumLimitPriceAsPercentage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_limit_price: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumLimitPrice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
