from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SameTypeOfTravelDocumentEnumeration(StrEnum):
    """
    Allowed values for Type of Travel Document ENTITLEMENT CONSTRAINT.
    """

    ANY = "any"
    SAME = "same"
    SAME_MEDIA = "sameMedia"
    SAME_SMARTCARD = "sameSmartcard"
    SAME_MOBILE_APP = "sameMobileApp"
    DIFFERENT = "different"
