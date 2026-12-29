from __future__ import annotations

from dataclasses import dataclass, field

from .air_submode_enumeration import AirSubmodeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AirSubmode:
    """
    TPEG pti08 Air submodes.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: AirSubmodeEnumeration = field(default=AirSubmodeEnumeration.UNKNOWN)
