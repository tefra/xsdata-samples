from __future__ import annotations

from dataclasses import dataclass

from .transfer_leg_ref_structure import TransferLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PtConnectionLegRefStructure(TransferLegRefStructure):
    """
    Type for Reference to a PT CONNECTION LEG.
    """
