from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .nuisance_facility_enumeration import NuisanceFacilityEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NuisanceFacility:
    """
    Classification of NUISANCE FACILITY type - TPEG pti23.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[NuisanceFacilityEnumeration] = field(
        default_factory=lambda: [
            NuisanceFacilityEnumeration.UNKNOWN,
        ],
        metadata={
            "tokens": True,
        },
    )
