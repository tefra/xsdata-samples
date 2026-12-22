from __future__ import annotations

from dataclasses import dataclass

from siri.models.link_projection_structure import LinkProjectionStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class LinkProjection(LinkProjectionStructure):
    """
    Projection as a geospatial polyline.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
