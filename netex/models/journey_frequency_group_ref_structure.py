from __future__ import annotations

from dataclasses import dataclass

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyFrequencyGroupRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a JOURNEY FREQUENCY GROUP.
    """
