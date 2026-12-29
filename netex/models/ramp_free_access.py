from __future__ import annotations

from dataclasses import dataclass, field

from .limitation_status_enumeration import LimitationStatusEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RampFreeAccess:
    """
    Whether a PLACE has ramp free access.

    Ramp free isn't necessary absolute. If a ramp is not steep, then a
    PLACE can still be considered ramp free.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: LimitationStatusEnumeration = field(
        default=LimitationStatusEnumeration.UNKNOWN
    )
