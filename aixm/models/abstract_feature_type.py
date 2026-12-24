from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_gmltype import AbstractGmltype
from aixm.models.bounded_by import BoundedBy
from aixm.models.location import Location
from aixm.models.priority_location import PriorityLocation

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractFeatureType(AbstractGmltype):
    """
    The basic feature model is given by the gml:AbstractFeatureType.

    The content model for gml:AbstractFeatureType adds two specific
    properties suitable for geographic features to the content model
    defined in gml:AbstractGMLType. The value of the gml:boundedBy property
    describes an envelope that encloses the entire feature instance, and is
    primarily useful for supporting rapid searching for features that occur
    in a particular location. The value of the gml:location property
    describes the extent, position or relative location of the feature.
    """

    bounded_by: BoundedBy | None = field(
        default=None,
        metadata={
            "name": "boundedBy",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "nillable": True,
        },
    )
    priority_location_or_location: PriorityLocation | Location | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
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
