from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NuisanceFacilityEnumeration(StrEnum):
    """
    Allowed values for Nuisance Facility: TPEG pti_table 23.

    Attributes:
        UNKNOWN:
        OTHER:
        SMOKING:
        NO_SMOKING:
        FAMILY_AREA:
        CHILDFREE_AREA:
        ANIMALS_ALLOWED: +v1.2.2
        NO_ANIMALS:
        BREASTFEEDING_FRIENDLY:
        MOBILE_PHONE_USE_ZONE:
        MOBILE_PHONE_FREE_ZONE:
    """

    UNKNOWN = "unknown"
    OTHER = "other"
    SMOKING = "smoking"
    NO_SMOKING = "noSmoking"
    FAMILY_AREA = "familyArea"
    CHILDFREE_AREA = "childfreeArea"
    ANIMALS_ALLOWED = "animalsAllowed"
    NO_ANIMALS = "noAnimals"
    BREASTFEEDING_FRIENDLY = "breastfeedingFriendly"
    MOBILE_PHONE_USE_ZONE = "mobilePhoneUseZone"
    MOBILE_PHONE_FREE_ZONE = "mobilePhoneFreeZone"
