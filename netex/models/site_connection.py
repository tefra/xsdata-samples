from __future__ import annotations

from dataclasses import dataclass, field

from .site_connection_version_structure import SiteConnectionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteConnection(SiteConnectionVersionStructure):
    """
    The physical (spatial) possibility to connect from one point to another
    in a SITE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
