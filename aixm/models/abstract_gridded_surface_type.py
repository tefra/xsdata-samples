from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_parametric_curve_surface_type import (
    AbstractParametricCurveSurfaceType,
)
from aixm.models.point_property import PointProperty
from aixm.models.pos import Pos
from aixm.models.pos_list import PosList

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGriddedSurfaceType(AbstractParametricCurveSurfaceType):
    rows: AbstractGriddedSurfaceType.Rows = field(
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

    @dataclass(kw_only=True)
    class Rows:
        row: list[AbstractGriddedSurfaceType.Rows.Row] = field(
            default_factory=list,
            metadata={
                "name": "Row",
                "type": "Element",
                "namespace": "http://www.opengis.net/gml/3.2",
                "min_occurs": 1,
            },
        )

        @dataclass(kw_only=True)
        class Row:
            pos_list_or_pos_or_point_property: list[
                PosList | Pos | PointProperty
            ] = field(
                default_factory=list,
                metadata={
                    "type": "Elements",
                    "choices": (
                        {
                            "name": "posList",
                            "type": PosList,
                            "namespace": "http://www.opengis.net/gml/3.2",
                        },
                        {
                            "name": "pos",
                            "type": Pos,
                            "namespace": "http://www.opengis.net/gml/3.2",
                        },
                        {
                            "name": "pointProperty",
                            "type": PointProperty,
                            "namespace": "http://www.opengis.net/gml/3.2",
                        },
                    ),
                    "min_occurs": 1,
                },
            )
