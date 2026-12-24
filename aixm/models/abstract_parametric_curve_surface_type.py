from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_surface_patch_type import AbstractSurfacePatchType
from aixm.models.aggregation_type import AggregationType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractParametricCurveSurfaceType(AbstractSurfacePatchType):
    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )
