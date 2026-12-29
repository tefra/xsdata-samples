from __future__ import annotations

from dataclasses import dataclass, field

from .on_becoming_enumeration import OnBecomingEnumeration
from .on_ceasing_enumeration import OnCeasingEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EligibilityChangePolicyVersionStructure(UsageParameterVersionStructure):
    """
    Type for ELIGIBILITY CHANGE POLICY.

    Attributes:
        on_becoming_eligible_policy: Policy to apply on product holder
            becoming eligible.
        on_ceasing_to_be_eligible_policy: Policy to apply on product
            holder ceasing to be eligible.
    """

    class Meta:
        name = "EligibilityChangePolicy_VersionStructure"

    on_becoming_eligible_policy: OnBecomingEnumeration | None = field(
        default=None,
        metadata={
            "name": "OnBecomingEligiblePolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noAction",
        },
    )
    on_ceasing_to_be_eligible_policy: OnCeasingEnumeration | None = field(
        default=None,
        metadata={
            "name": "OnCeasingToBeEligiblePolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
