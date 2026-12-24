from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.fault import Fault
from datexii.models.vms_fault_enum_2 import VmsFaultEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsFault(Fault):
    vms_fault: VmsFaultEnum2 = field(
        metadata={
            "name": "vmsFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    vms_fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsFaultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
