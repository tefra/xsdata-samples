from __future__ import annotations

from dataclasses import dataclass

from .pt_connection_leg_ref_structure import PtConnectionLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PtConnectionLegRef(PtConnectionLegRefStructure):
    """
    Reference to a PT CONNECTION LEG. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
