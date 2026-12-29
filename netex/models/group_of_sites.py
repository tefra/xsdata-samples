from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_sites_version_structure import GroupOfSitesVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSites(GroupOfSitesVersionStructure):
    """
    A grouping of SITEs which will be commonly referenced for a specific
    purpose. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
