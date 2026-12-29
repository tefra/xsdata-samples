from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .frame_containment_structure import FrameContainmentStructure
from .rounding import Rounding

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundingsRelStructure(FrameContainmentStructure):
    """
    Set of FARE ROUNDING parameters such as rounding steps.
    """

    class Meta:
        name = "roundings_RelStructure"

    rounding: Sequence[Rounding] = field(
        default_factory=list,
        metadata={
            "name": "Rounding",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
