from __future__ import annotations

from dataclasses import dataclass, field

from .off_site_path_link_version_structure import (
    OffSitePathLinkVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OffSitePathLink(OffSitePathLinkVersionStructure):
    """
    A link outside of a SITE between any two PLACEs ( PLACES PATH
    JUNCTIONs) that represents a step in a possible route for pedestrians,
    cyclists or other out of vehicle passengers within or between a PLACE.
    +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
