from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.catalogue_information import CatalogueInformation
from datexii.models.device_component_enum_2 import DeviceComponentEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.fault import Fault
from datexii.models.fault_impact_on_data_enum_2 import FaultImpactOnDataEnum2
from datexii.models.fault_type_enum_2 import FaultTypeEnum2
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DeviceFault(Fault):
    fault_type: FaultTypeEnum2 = field(
        metadata={
            "name": "faultType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    fault_instructions: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "faultInstructions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    fault_impact_on_data: list[FaultImpactOnDataEnum2] = field(
        default_factory=list,
        metadata={
            "name": "faultImpactOnData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    fault_component: str | None = field(
        default=None,
        metadata={
            "name": "faultComponent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    fault_component_type: DeviceComponentEnum2 | None = field(
        default=None,
        metadata={
            "name": "faultComponentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    fault_object_information: CatalogueInformation | None = field(
        default=None,
        metadata={
            "name": "faultObjectInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    device_fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_deviceFaultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
