from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vms_controller_fault_enum_1 import VmsControllerFaultEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsControllerFaultEnum2:
    class Meta:
        name = "_VmsControllerFaultEnum"

    value: VmsControllerFaultEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
