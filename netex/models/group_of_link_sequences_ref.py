from __future__ import annotations

from dataclasses import dataclass

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfLinkSequencesRef(GroupOfEntitiesRefStructure):
    """
    Reference to a GROUP OF LINK SEQUENCEs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
