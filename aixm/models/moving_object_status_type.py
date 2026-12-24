from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_time_slice_type import AbstractTimeSliceType
from aixm.models.direction_property_type import DirectionPropertyType
from aixm.models.geometry_array_property_type import GeometryPropertyType
from aixm.models.location import Location
from aixm.models.location_name import LocationName
from aixm.models.location_reference import LocationReference
from aixm.models.measure_type import MeasureType
from aixm.models.pos import Pos
from aixm.models.priority_location import PriorityLocation
from aixm.models.status import Status
from aixm.models.status_reference import StatusReference

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MovingObjectStatusType(AbstractTimeSliceType):
    choice: (
        GeometryPropertyType
        | Pos
        | LocationName
        | LocationReference
        | PriorityLocation
        | Location
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "position",
                    "type": GeometryPropertyType,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "pos",
                    "type": Pos,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "locationName",
                    "type": LocationName,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "locationReference",
                    "type": LocationReference,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "priorityLocation",
                    "type": PriorityLocation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "location",
                    "type": Location,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    speed: MeasureType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    bearing: DirectionPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    acceleration: MeasureType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    elevation: MeasureType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    status: Status | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    status_reference: StatusReference | None = field(
        default=None,
        metadata={
            "name": "statusReference",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
