from __future__ import annotations

from dataclasses import dataclass, field

from .mode_of_operation_value_structure import ModeOfOperationValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ModeOfOperation(ModeOfOperationValueStructure):
    """
    The use of any kind of vehicle to perform a trip using any mode of
    operation, this can be a CONVENTIONAL, ALTERNATIVE or a PERSONAL MODE
    OF OPERATION. +v1.2.2.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
