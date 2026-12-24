from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.junction_classification_enum_2 import (
    JunctionClassificationEnum2,
)
from datexii.models.multilingual_string import MultilingualString
from datexii.models.road_information import RoadInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class JunctionInformation:
    junction_classification: JunctionClassificationEnum2 | None = field(
        default=None,
        metadata={
            "name": "junctionClassification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    junction_name: MultilingualString = field(
        metadata={
            "name": "junctionName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    junction_number: str | None = field(
        default=None,
        metadata={
            "name": "junctionNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        },
    )
    motorway: RoadInformation | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    intersection_destination_motorway: list[RoadInformation] = field(
        default_factory=list,
        metadata={
            "name": "intersectionDestinationMotorway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    junction_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_junctionInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
