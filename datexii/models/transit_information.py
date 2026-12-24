from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.service_information import ServiceInformation
from datexii.models.transit_service_information_enum_2 import (
    TransitServiceInformationEnum2,
)
from datexii.models.transit_service_type_enum_2 import TransitServiceTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TransitInformation(ServiceInformation):
    journey_destination: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "journeyDestination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    journey_origin: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "journeyOrigin",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    journey_reference: str | None = field(
        default=None,
        metadata={
            "name": "journeyReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    transit_service_information: TransitServiceInformationEnum2 = field(
        metadata={
            "name": "transitServiceInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    transit_service_type: TransitServiceTypeEnum2 = field(
        metadata={
            "name": "transitServiceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    scheduled_departure_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "scheduledDepartureTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    transit_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_transitInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
