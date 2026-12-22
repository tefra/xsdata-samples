from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.water_submodes_of_transport_enumeration import (
    WaterSubmodesOfTransportEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class WaterSubmode:
    """
    TPEG Pti07 and Pts107 "WaterTransportService" submodes.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: WaterSubmodesOfTransportEnumeration = field(
        default=WaterSubmodesOfTransportEnumeration.UNKNOWN
    )
