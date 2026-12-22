from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.roadside_reference_point_primary_location import (
    RoadsideReferencePointPrimaryLocation,
)
from siri.models.roadside_reference_point_secondary_location import (
    RoadsideReferencePointSecondaryLocation,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class RoadsideReferencePointLinear:
    roadside_reference_point_primary_location: RoadsideReferencePointPrimaryLocation = field(
        metadata={
            "name": "roadsideReferencePointPrimaryLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    roadside_reference_point_secondary_location: RoadsideReferencePointSecondaryLocation = field(
        metadata={
            "name": "roadsideReferencePointSecondaryLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    roadside_reference_point_linear_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "roadsideReferencePointLinearExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
