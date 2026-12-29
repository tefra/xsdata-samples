from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .mobility_facility_enumeration import MobilityFacilityEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityFacilityList:
    """
    List of MOBILITY FACILITies.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[MobilityFacilityEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
