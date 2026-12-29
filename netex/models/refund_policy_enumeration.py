from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RefundPolicyEnumeration(StrEnum):
    """
    Allowed values for Refund Policy.
    """

    ANY = "any"
    ILLNESS = "illness"
    DEATH = "death"
    MATERNITY = "maternity"
    REDUNDANCY = "redundancy"
    CHANGE_OF_EMPLOYMENT = "changeOfEmployment"
    CHANGE_OF_RESIDENCE = "changeOfResidence"
    NONE = "none"
    OTHER = "other"
