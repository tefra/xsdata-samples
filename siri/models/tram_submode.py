from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.tram_submodes_of_transport_enumeration import (
    TramSubmodesOfTransportEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TramSubmode:
    """
    TPEG Pti06 tram and Pts104 "UrbanRailwayService" submodes.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: TramSubmodesOfTransportEnumeration = field(
        default=TramSubmodesOfTransportEnumeration.UNKNOWN
    )
