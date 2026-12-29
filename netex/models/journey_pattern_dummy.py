from __future__ import annotations

from dataclasses import dataclass

from .sections_in_sequence_rel_structure import LinkSequenceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternDummy(LinkSequenceVersionStructure):
    """
    Dummy Supertype for JOURNEY PATTERN.
    """

    class Meta:
        name = "JourneyPattern_Dummy"
        namespace = "http://www.netex.org.uk/netex"
