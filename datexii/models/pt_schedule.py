from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlTime

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.public_transport_type_enum_3 import (
    PublicTransportTypeEnum3,
)
from datexii.models.public_transport_vehicle_type_3 import (
    PublicTransportVehicleType3,
)
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class PtSchedule:
    last_updated: XmlDateTime = field(
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    line: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "max_length": 1024,
        },
    )
    next_departures: list[XmlTime] = field(
        default_factory=list,
        metadata={
            "name": "nextDepartures",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    destination: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    interval: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    travel_time_to_destination: float | None = field(
        default=None,
        metadata={
            "name": "travelTimeToDestination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_type: list[PublicTransportTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "ptType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_vehicle_type: PublicTransportVehicleType3 | None = field(
        default=None,
        metadata={
            "name": "ptVehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_vehicle_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ptVehicleName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_operator: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ptOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    validity: Validity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_schedule_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ptScheduleExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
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
