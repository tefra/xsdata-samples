from __future__ import annotations

from dataclasses import dataclass

from .group_of_points_ref_structure import GroupOfPointsRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfPointsRef(GroupOfPointsRefStructure):
    """
    Reference to a GROUP OF POINTs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
