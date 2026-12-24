from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.fault import Fault
from datexii.models.vms_controller_fault_enum_2 import VmsControllerFaultEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsControllerFault(Fault):
    vms_controller_fault: VmsControllerFaultEnum2 = field(
        metadata={
            "name": "vmsControllerFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    vms_controller_fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsControllerFaultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
