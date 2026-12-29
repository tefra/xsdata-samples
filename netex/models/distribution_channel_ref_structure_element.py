from __future__ import annotations

from dataclasses import dataclass

from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistributionChannelRefStructureElement(TypeOfValueRefStructure):
    """
    Type for Reference to a DISTRIBUTION CHANNEL.
    """
