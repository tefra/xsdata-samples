from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .commercial_profile_eligibility import CommercialProfileEligibility
from .containment_aggregation_structure import ContainmentAggregationStructure
from .residential_qualification_eligibility import (
    ResidentialQualificationEligibility,
)
from .user_profile_eligibility import UserProfileEligibility

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerEligibilitiesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of CUSTOMER ELIGIBILITY.s.
    """

    class Meta:
        name = "customerEligibilities_RelStructure"

    customer_eligibility_dummy: Sequence[
        ResidentialQualificationEligibility
        | CommercialProfileEligibility
        | UserProfileEligibility
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ResidentialQualificationEligibility",
                    "type": ResidentialQualificationEligibility,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CommercialProfileEligibility",
                    "type": CommercialProfileEligibility,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UserProfileEligibility",
                    "type": UserProfileEligibility,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
