from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.integer_metre_distance_value import (
    IntegerMetreDistanceValue,
)
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.special_location_enum_2 import SpecialLocationEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class RelatedLocation:
    name: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    special_location: SpecialLocationEnum2 | None = field(
        default=None,
        metadata={
            "name": "specialLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    location_reference: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    distance_from_origin: IntegerMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "distanceFromOrigin",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    related_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_relatedLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
