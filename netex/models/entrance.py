from __future__ import annotations

from dataclasses import dataclass

from .site_entrance_version_structure import SiteEntranceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Entrance(SiteEntranceVersionStructure):
    """
    A physical entrance or exit to/from a SITE.

    May be a door, barrier, gate or other recognizable point of access. The
    ENTRANCE is an abstract Transmodel object and therefore should not be
    used as an instance (use specialisations like StopPlaceEntrance,
    PointOfInterestEntrance, etc.). It still has abstract="false" for
    backward compatibility, but using it as an instance is DEPRECATED from
    v2.0 and it will be formally changed to abstract in v3.0. -v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
