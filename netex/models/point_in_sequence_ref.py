from __future__ import annotations

from dataclasses import dataclass

from .point_in_sequence_ref_structure import PointInSequenceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointInSequenceRef(PointInSequenceRefStructure):
    """
    Reference to a POINT IN SEQUENCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
