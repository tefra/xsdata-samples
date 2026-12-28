from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.device_component_enum_2 import DeviceComponentEnum2
from datexii.models.device_reference import DeviceReference
from datexii.models.device_type_enum_2 import DeviceTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.physical_device_details import PhysicalDeviceDetails
from datexii.models.point_location import PointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class Device:
    type_of_device: DeviceTypeEnum2 = field(
        metadata={
            "name": "typeOfDevice",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    last_update_of_device_information: XmlDateTime = field(
        metadata={
            "name": "lastUpdateOfDeviceInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    external_device_id: str | None = field(
        default=None,
        metadata={
            "name": "externalDeviceId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    last_device_check: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastDeviceCheck",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    software_version: str | None = field(
        default=None,
        metadata={
            "name": "softwareVersion",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    software_version_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "softwareVersionDate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    additional_device_information: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "additionalDeviceInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    ip_address: str | None = field(
        default=None,
        metadata={
            "name": "ipAddress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
            "pattern": r"^(?:((1?[0-9]?[0-9]|2[0-4][0-9]|25[0-5])\.){3}(1?[0-9]?[0-9]|2[0-4][0-9]|25[0-5]))$",
        },
    )
    port_number: int | None = field(
        default=None,
        metadata={
            "name": "portNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "min_inclusive": 0,
            "max_inclusive": 65535,
        },
    )
    accountable_authority: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "accountableAuthority",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    point_location: PointLocation = field(
        metadata={
            "name": "pointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    physical_device_details: PhysicalDeviceDetails | None = field(
        default=None,
        metadata={
            "name": "physicalDeviceDetails",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    component: list[Component] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    depends_on: list[DeviceReference] = field(
        default_factory=list,
        metadata={
            "name": "dependsOn",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    device_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_deviceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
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


@dataclass(kw_only=True)
class Component(Device):
    component_type: DeviceComponentEnum2 = field(
        metadata={
            "name": "componentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    component_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_componentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
