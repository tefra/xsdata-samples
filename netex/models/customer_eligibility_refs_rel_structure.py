from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .commercial_profile_eligibility_ref import CommercialProfileEligibilityRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .residential_qualification_eligibility_ref import (
    ResidentialQualificationEligibilityRef,
)
from .user_profile_eligibility_ref import UserProfileEligibilityRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerEligibilityRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of USER PROFILE ELIGIBILITies.
    """

    class Meta:
        name = "customerEligibilityRefs_RelStructure"

    customer_eligibility_ref: Sequence[
        ResidentialQualificationEligibilityRef
        | CommercialProfileEligibilityRef
        | UserProfileEligibilityRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ResidentialQualificationEligibilityRef",
                    "type": ResidentialQualificationEligibilityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CommercialProfileEligibilityRef",
                    "type": CommercialProfileEligibilityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UserProfileEligibilityRef",
                    "type": UserProfileEligibilityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
