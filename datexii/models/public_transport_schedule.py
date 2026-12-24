from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlTime

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.public_transport_type_enum_4 import (
    PublicTransportTypeEnum4,
)
from datexii.models.public_transport_vehicle_type_4 import (
    PublicTransportVehicleType4,
)
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PublicTransportSchedule:
    last_updated: XmlDateTime = field(
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    line: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        },
    )
    next_departures: list[XmlTime] = field(
        default_factory=list,
        metadata={
            "name": "nextDepartures",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    destination: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    interval: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    travel_time_to_destination: float | None = field(
        default=None,
        metadata={
            "name": "travelTimeToDestination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    pt_type: list[PublicTransportTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "ptType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    pt_vehicle_type: PublicTransportVehicleType4 | None = field(
        default=None,
        metadata={
            "name": "ptVehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    pt_vehicle_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ptVehicleName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    pt_operator: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ptOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    validity: Validity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    public_transport_schedule_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_publicTransportScheduleExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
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
