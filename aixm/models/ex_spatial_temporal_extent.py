from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ex_spatial_temporal_extent_type import (
    ExSpatialTemporalExtentType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class ExSpatialTemporalExtent(ExSpatialTemporalExtentType):
    class Meta:
        name = "EX_SpatialTemporalExtent"
        namespace = "http://www.isotc211.org/2005/gmd"
