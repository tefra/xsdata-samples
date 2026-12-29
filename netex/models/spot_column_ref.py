from __future__ import annotations

from dataclasses import dataclass

from .spot_column_ref_structure import SpotColumnRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotColumnRef(SpotColumnRefStructure):
    """
    Reference to a SPOT COLUMN. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
