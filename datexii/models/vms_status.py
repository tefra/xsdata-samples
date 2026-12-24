from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.managed_logical_location import ManagedLogicalLocation
from datexii.models.vms_configuration import VmsConfiguration
from datexii.models.vms_fault import VmsFault
from datexii.models.vms_status_message_index_vms_message import (
    VmsStatusMessageIndexVmsMessage,
)
from datexii.models.working_status_enum_2 import WorkingStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsStatus:
    flashing_lights_on: bool | None = field(
        default=None,
        metadata={
            "name": "flashingLightsOn",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    remaining_power_capacity: float | None = field(
        default=None,
        metadata={
            "name": "remainingPowerCapacity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    status_update_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "statusUpdateTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    sequencing_interval: float | None = field(
        default=None,
        metadata={
            "name": "sequencingInterval",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    working_status: WorkingStatusEnum2 | None = field(
        default=None,
        metadata={
            "name": "workingStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_dynamic_configuration: VmsConfiguration | None = field(
        default=None,
        metadata={
            "name": "vmsDynamicConfiguration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_message: list[VmsStatusMessageIndexVmsMessage] = field(
        default_factory=list,
        metadata={
            "name": "vmsMessage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_location_override: Location | None = field(
        default=None,
        metadata={
            "name": "vmsLocationOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    managed_logical_location_override: ManagedLogicalLocation | None = field(
        default=None,
        metadata={
            "name": "managedLogicalLocationOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_fault: list[VmsFault] = field(
        default_factory=list,
        metadata={
            "name": "vmsFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
