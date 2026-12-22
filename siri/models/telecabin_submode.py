from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.telecabin_submodes_of_transport_enumeration import (
    TelecabinSubmodesOfTransportEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TelecabinSubmode:
    """
    TPEG Pti09 telecabin and Pts109 "GondolaCableCarService" submodes.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: TelecabinSubmodesOfTransportEnumeration = field(
        default=TelecabinSubmodesOfTransportEnumeration.UNKNOWN
    )
