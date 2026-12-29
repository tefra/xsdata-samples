from __future__ import annotations

from dataclasses import dataclass

from .time_structure_factor_ref_structure import (
    TimeStructureFactorRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeStructureFactorRef(TimeStructureFactorRefStructure):
    """
    Reference to a TIME STRUCTURE FACTOR.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
