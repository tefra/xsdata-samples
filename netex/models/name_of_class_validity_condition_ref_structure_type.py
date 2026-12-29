from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassValidityConditionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ValidityCondition.
    """

    AVAILABILITY_CONDITION = "AvailabilityCondition"
    SIMPLE_AVAILABILITY_CONDITION = "SimpleAvailabilityCondition"
    SIMPLE_VALIDITY_CONDITION = "SimpleValidityCondition"
    VALID_BETWEEN = "ValidBetween"
    VALID_DURING = "ValidDuring"
    VALIDITY_CONDITION = "ValidityCondition"
    VALIDITY_PERIOD = "ValidityPeriod"
    VALIDITY_RULE_PARAMETER = "ValidityRuleParameter"
    VALIDITY_TRIGGER = "ValidityTrigger"
