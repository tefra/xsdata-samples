from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOnboardStayRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OnboardStay.
    """

    ONBOARD_STAY = "OnboardStay"
