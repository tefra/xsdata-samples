from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FrequencyOfUseTypeEnumeration(StrEnum):
    """
    Allowed values for FREQUENCY OF USE Type.

    Attributes:
        NONE: Product may not be used within allowed period.
        UNLIMITED: Unlimited use may be made of the product within
            allowed period.
        LIMITED: Product may be used up to a limited amount within
            allowed period.
        TWICE_ADAY: Product may be used twice a day within allowed
            period.
        SINGLE: Product may be used once within allowed period.
    """

    NONE = "none"
    UNLIMITED = "unlimited"
    LIMITED = "limited"
    TWICE_ADAY = "twiceADay"
    SINGLE = "single"
