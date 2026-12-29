from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DynamicAdvertisementEnumeration(StrEnum):
    """
    Allowed values for Dynamic Advertisement.

    Attributes:
        ALWAYS: Stop is always advertised to public.
        NEVER: Stop is not advertised to public.
        ONLY_IF_ORDERED: Stop is only advertised to public if they
            booked to go to stop.
        ONLY_IF_SIGNED_ON: Stop is only advertised to public if they are
            logged into system.
    """

    ALWAYS = "always"
    NEVER = "never"
    ONLY_IF_ORDERED = "onlyIfOrdered"
    ONLY_IF_SIGNED_ON = "onlyIfSignedOn"
