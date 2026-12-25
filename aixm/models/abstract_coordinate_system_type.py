from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.aggregation_type import AggregationType
from aixm.models.axis import Axis
from aixm.models.identified_object_type import IdentifiedObjectType
from aixm.models.uses_axis import UsesAxis

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractCoordinateSystemType(IdentifiedObjectType):
    uses_axis_or_axis: list[UsesAxis | Axis] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesAxis",
                    "type": UsesAxis,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "axis",
                    "type": Axis,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "min_occurs": 1,
        },
    )
    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )
