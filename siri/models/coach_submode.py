from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.coach_submodes_of_transport_enumeration import (
    CoachSubmodesOfTransportEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CoachSubmode:
    """
    TPEG Pti03 and Pts103 "CoachService" submodes.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: CoachSubmodesOfTransportEnumeration = field(
        default=CoachSubmodesOfTransportEnumeration.UNKNOWN
    )
