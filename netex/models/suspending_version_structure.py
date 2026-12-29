from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .suspension_policy_enumeration import SuspensionPolicyEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SuspendingVersionStructure(UsageParameterVersionStructure):
    """
    Type for SUSPENDING.

    Attributes:
        suspension_policy: Allowed policies for suspending term of
            product.
        qualification_period: Minimum duration that must have occurred
            before a suspension is allowed.
        qualification_percent: Minimum proportion of term that must have
            occurred before a suspension is allowed.
        minimum_suspension_period: Minimum duration allowed for a
            suspension.
        maximum_suspension_period: Maximum duration allowed for a
            suspension.
        maximum_number_of_suspensions_per_term: Maximum duration allowed
            for a suspension. with the term of the fare product or
            subscription.
    """

    class Meta:
        name = "Suspending_VersionStructure"

    suspension_policy: Sequence[SuspensionPolicyEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "SuspensionPolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    qualification_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "QualificationPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    qualification_percent: Decimal | None = field(
        default=None,
        metadata={
            "name": "QualificationPercent",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_suspension_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumSuspensionPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_suspension_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumSuspensionPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_suspensions_per_term: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfSuspensionsPerTerm",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
