from __future__ import annotations

from dataclasses import dataclass

from .group_of_sites_ref_structure import GroupOfSitesRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSitesRef(GroupOfSitesRefStructure):
    """
    Reference to a GROUP OF SITEs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
