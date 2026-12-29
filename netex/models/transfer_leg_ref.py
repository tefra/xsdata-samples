from __future__ import annotations

from dataclasses import dataclass

from .transfer_leg_ref_structure import TransferLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferLegRef(TransferLegRefStructure):
    """
    Reference to a TRANSFER LEG. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
