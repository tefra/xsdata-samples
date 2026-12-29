from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .lighting_control_facility_enumeration import (
    LightingControlFacilityEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LightingControlFacilityList:
    """
    List of lighting control FACILITies.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[LightingControlFacilityEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
