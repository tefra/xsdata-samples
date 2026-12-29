from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_machine_readability_ref import TypeOfMachineReadabilityRef
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfMediumAccessDeviceValueStructure(TypeOfValueVersionStructure):
    """
    Type for a TYPE OF MEDIUM ACCESS DEVICE.
    """

    class Meta:
        name = "TypeOfMediumAccessDevice_ValueStructure"

    type_of_machine_readability_ref: TypeOfMachineReadabilityRef | None = (
        field(
            default=None,
            metadata={
                "name": "TypeOfMachineReadabilityRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
