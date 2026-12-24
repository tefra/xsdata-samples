from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.accessibility_enum_4 import AccessibilityEnum4
from datexii.models.amenities import Amenities
from datexii.models.associated_facility_2 import AssociatedFacility2
from datexii.models.dimension_2 import Dimension2
from datexii.models.extension_type import ExtensionType
from datexii.models.external_identifier import ExternalIdentifier
from datexii.models.image_2 import Image2
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_hours_2 import OperatingHours2
from datexii.models.organisation_2 import Organisation2
from datexii.models.rates_2 import Rates2
from datexii.models.url_link import UrlLink
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class FacilityObject2:
    class Meta:
        name = "FacilityObject"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    alias: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    accessibility: list[AccessibilityEnum4] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    additional_information: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "additionalInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    external_identifier: list[ExternalIdentifier] = field(
        default_factory=list,
        metadata={
            "name": "externalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    information_website: list[UrlLink] = field(
        default_factory=list,
        metadata={
            "name": "informationWebsite",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    photo_url: list[UrlLink] = field(
        default_factory=list,
        metadata={
            "name": "photoUrl",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    photo: list[Image2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operating_hours: OperatingHours2 | None = field(
        default=None,
        metadata={
            "name": "operatingHours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    location_reference: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    owner: Organisation2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operator: Organisation2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    helpdesk: Organisation2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    associated_facility: list[AssociatedFacility2] = field(
        default_factory=list,
        metadata={
            "name": "associatedFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rates: Rates2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    applicable_for_vehicles: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "applicableForVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    dimension: Dimension2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    amenities: Amenities | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    facility_object_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityObjectExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
