from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCustomerEligibilityRefStructureType(StrEnum):
    COMMERCIAL_PROFILE_ELIGIBILITY = "CommercialProfileEligibility"
    RESIDENTIAL_QUALIFICATION_ELIGIBILITY = (
        "ResidentialQualificationEligibility"
    )
    USER_PROFILE_ELIGIBILITY = "UserProfileEligibility"
