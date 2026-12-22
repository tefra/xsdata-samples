from __future__ import annotations

from dataclasses import dataclass

from siri.models.zone_projection_structure import ZoneProjectionStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class ZoneProjection(ZoneProjectionStructure):
    """
    PROJECTION onto a geospatial zone.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
