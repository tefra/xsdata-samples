from __future__ import annotations

from dataclasses import dataclass, field

from .access_mode_enumeration import AccessModeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessMode:
    """
    Access MODE for SITEs and VEHICLE MEETING POINTs.

    Also used for TRANSFER and if in OTHER LEG of the TRIP a monomodal
    non-public transport is used.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: AccessModeEnumeration = field()
