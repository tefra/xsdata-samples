from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.air_submodes_of_transport_enumeration import (
    AirSubmodesOfTransportEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AirSubmode:
    """
    TPEG Pti08 and Pts108 "AirService" submodes.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: AirSubmodesOfTransportEnumeration = field(
        default=AirSubmodesOfTransportEnumeration.UNKNOWN
    )
