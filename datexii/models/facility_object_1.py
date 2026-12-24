from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.accessibility_enum_3 import AccessibilityEnum3
from datexii.models.associated_facility_1 import AssociatedFacility1
from datexii.models.dimension_1 import Dimension1
from datexii.models.extension_type import ExtensionType
from datexii.models.image_1 import Image1
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_hours_1 import OperatingHours1
from datexii.models.organisation_1 import Organisation1
from datexii.models.rates_1 import Rates1
from datexii.models.url_link import UrlLink
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class FacilityObject1:
    class Meta:
        name = "FacilityObject"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    alias: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    external_identifier: str | None = field(
        default=None,
        metadata={
            "name": "externalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    accessibility: list[AccessibilityEnum3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    additional_information: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "additionalInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    information_website: list[UrlLink] = field(
        default_factory=list,
        metadata={
            "name": "informationWebsite",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    photo_url: list[UrlLink] = field(
        default_factory=list,
        metadata={
            "name": "photoUrl",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    photo: list[Image1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operating_hours: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "operatingHours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    location_reference: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    owner: Organisation1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operator: Organisation1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    associated_facility: list[AssociatedFacility1] = field(
        default_factory=list,
        metadata={
            "name": "associatedFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rates: Rates1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    applicable_for_vehicles: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "applicableForVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    dimension: Dimension1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    facility_object_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityObjectExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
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
