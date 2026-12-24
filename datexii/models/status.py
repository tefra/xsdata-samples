from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.catalogue_information import CatalogueInformation
from datexii.models.device_health_enum_2 import DeviceHealthEnum2
from datexii.models.device_power import DevicePower
from datexii.models.device_reference import DeviceReference
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operational_state import OperationalState
from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class Status:
    health: DeviceHealthEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    status_description: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "statusDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    last_status_change: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastStatusChange",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    last_status_update: XmlDateTime = field(
        metadata={
            "name": "lastStatusUpdate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    related_fault: list[VersionedReference] = field(
        default_factory=list,
        metadata={
            "name": "relatedFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    device_reference: DeviceReference = field(
        metadata={
            "name": "deviceReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    operational_state: OperationalState | None = field(
        default=None,
        metadata={
            "name": "operationalState",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    status_catalogue_information: CatalogueInformation | None = field(
        default=None,
        metadata={
            "name": "statusCatalogueInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    device_power: list[DevicePower] = field(
        default_factory=list,
        metadata={
            "name": "devicePower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_statusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
