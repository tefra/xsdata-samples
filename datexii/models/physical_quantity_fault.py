from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.fault import Fault
from datexii.models.physical_quantity_fault_enum_2 import (
    PhysicalQuantityFaultEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class PhysicalQuantityFault(Fault):
    physical_quantity_fault_type: PhysicalQuantityFaultEnum2 = field(
        metadata={
            "name": "physicalQuantityFaultType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    physical_quantity_fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_physicalQuantityFaultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
