from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassProjectionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Projection.
    """

    COMPLEX_FEATURE_PROJECTION = "ComplexFeatureProjection"
    LINK_PROJECTION = "LinkProjection"
    LINK_SEQUENCE_PROJECTION = "LinkSequenceProjection"
    POINT_PROJECTION = "PointProjection"
    TOPOGRAPHIC_PROJECTION = "TopographicProjection"
    ZONE_PROJECTION = "ZoneProjection"
