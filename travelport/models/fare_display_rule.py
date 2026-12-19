from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.rule_advanced_purchase import RuleAdvancedPurchase
from travelport.models.rule_charges import RuleCharges
from travelport.models.rule_length_of_stay import RuleLengthOfStay

__NAMESPACE__ = "http://www.travelport.com/schema/air_v52_0"


@dataclass(kw_only=True)
class FareDisplayRule:
    """
    Fare Display Rule Container.
    """

    class Meta:
        namespace = "http://www.travelport.com/schema/air_v52_0"

    rule_advanced_purchase: RuleAdvancedPurchase | None = field(
        default=None,
        metadata={
            "name": "RuleAdvancedPurchase",
            "type": "Element",
        },
    )
    rule_length_of_stay: RuleLengthOfStay | None = field(
        default=None,
        metadata={
            "name": "RuleLengthOfStay",
            "type": "Element",
        },
    )
    rule_charges: RuleCharges | None = field(
        default=None,
        metadata={
            "name": "RuleCharges",
            "type": "Element",
        },
    )
    rule_number: str | None = field(
        default=None,
        metadata={
            "name": "RuleNumber",
            "type": "Attribute",
        },
    )
    source: str | None = field(
        default=None,
        metadata={
            "name": "Source",
            "type": "Attribute",
        },
    )
    tariff_number: str | None = field(
        default=None,
        metadata={
            "name": "TariffNumber",
            "type": "Attribute",
        },
    )
