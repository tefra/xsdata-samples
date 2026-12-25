from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_geometry_type import AbstractGeometryType
from aixm.models.grid_limits_type import GridLimitsType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GridType(AbstractGeometryType):
    limits: GridLimitsType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    axis_labels_or_axis_name: list[GridType.AxisLabels | GridType.AxisName] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "axisLabels",
                        "type": ForwardRef("GridType.AxisLabels"),
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "axisName",
                        "type": ForwardRef("GridType.AxisName"),
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
    dimension: int = field(
        metadata={
            "type": "Attribute",
        }
    )

    @dataclass(kw_only=True)
    class AxisLabels:
        value: list[str] = field(
            default_factory=list,
            metadata={
                "tokens": True,
            },
        )

    @dataclass(kw_only=True)
    class AxisName:
        value: str = field()
