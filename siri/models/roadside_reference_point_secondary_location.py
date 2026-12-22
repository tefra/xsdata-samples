from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.roadside_reference_point import RoadsideReferencePoint

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class RoadsideReferencePointSecondaryLocation:
    roadside_reference_point: RoadsideReferencePoint = field(
        metadata={
            "name": "roadsideReferencePoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    roadside_reference_point_secondary_location_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "roadsideReferencePointSecondaryLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
