from __future__ import annotations

from dataclasses import dataclass

from .leg_ref_structure import LegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferLegRefStructure(LegRefStructure):
    """
    Type for Reference to a TRANSFER LEG.
    """
