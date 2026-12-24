from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.carriageway import Carriageway
from datexii.models.direction_purpose_enum_2 import DirectionPurposeEnum2
from datexii.models.geographic_characteristic_enum_2 import (
    GeographicCharacteristicEnum2,
)
from datexii.models.infrastructure_descriptor_enum_2 import (
    InfrastructureDescriptorEnum2,
)
from datexii.models.multilingual_string import MultilingualString
from datexii.models.named_area import NamedArea
from datexii.models.relative_position_on_carriageway_enum_2 import (
    RelativePositionOnCarriagewayEnum2,
)
from datexii.models.road_information import RoadInformation
from datexii.models.supplementary_positional_description_extension_type import (
    SupplementaryPositionalDescriptionExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class SupplementaryPositionalDescription:
    direction_purpose: DirectionPurposeEnum2 | None = field(
        default=None,
        metadata={
            "name": "directionPurpose",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    geographic_descriptor: GeographicCharacteristicEnum2 | None = field(
        default=None,
        metadata={
            "name": "geographicDescriptor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    infrastructure_descriptor: InfrastructureDescriptorEnum2 | None = field(
        default=None,
        metadata={
            "name": "infrastructureDescriptor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    length_affected: float | None = field(
        default=None,
        metadata={
            "name": "lengthAffected",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    location_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "locationDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    position_on_carriageway: RelativePositionOnCarriagewayEnum2 | None = field(
        default=None,
        metadata={
            "name": "positionOnCarriageway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    sequential_ramp_number: int | None = field(
        default=None,
        metadata={
            "name": "sequentialRampNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    carriageway: list[Carriageway] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    named_area: NamedArea | None = field(
        default=None,
        metadata={
            "name": "namedArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    road_information: list[RoadInformation] = field(
        default_factory=list,
        metadata={
            "name": "roadInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    supplementary_positional_description_extension: (
        SupplementaryPositionalDescriptionExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_supplementaryPositionalDescriptionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    location_precision: int | None = field(
        default=None,
        metadata={
            "name": "locationPrecision",
            "type": "Attribute",
        },
    )
