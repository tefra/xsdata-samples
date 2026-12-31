from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_parametric_curve_surface_type import (
    AbstractParametricCurveSurfaceType,
)
from aixm.models.point_grid_rows import PointGridRows

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGriddedSurfaceType(AbstractParametricCurveSurfaceType):
    rows: PointGridRows = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    rows_attribute: int | None = field(
        default=None,
        metadata={
            "name": "rows",
            "type": "Attribute",
        },
    )
    columns: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
