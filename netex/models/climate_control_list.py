from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .climate_control_enumeration import ClimateControlEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClimateControlList:
    """
    List of CLIMATE CONTROL FACILITies.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[ClimateControlEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
