from __future__ import annotations

from dataclasses import dataclass, field

from .rental_penalty_policy_type_enumeration import (
    RentalPenaltyPolicyTypeEnumeration,
)
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalPenaltyPolicyVersionStructure(UsageParameterVersionStructure):
    """
    Type for RENTAL PENALTY POLICY.

    Attributes:
        rental_penalty_policy_type: Type of RENTAL PENALTY POLICY type.
        penalty_fee: Transgression results in penalty fee.
        immobilisation: Transgression results in Immobilisation.
        disbarring: Transgression results in loss of membership.
        suspension: Transgression results in suspension of membership.
    """

    class Meta:
        name = "RentalPenaltyPolicy_VersionStructure"

    rental_penalty_policy_type: RentalPenaltyPolicyTypeEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "RentalPenaltyPolicyType",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    penalty_fee: bool | None = field(
        default=None,
        metadata={
            "name": "PenaltyFee",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    immobilisation: bool | None = field(
        default=None,
        metadata={
            "name": "Immobilisation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    disbarring: bool | None = field(
        default=None,
        metadata={
            "name": "Disbarring",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    suspension: bool | None = field(
        default=None,
        metadata={
            "name": "Suspension",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
