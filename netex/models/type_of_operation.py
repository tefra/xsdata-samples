from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_operation_value_structure import TypeOfOperationValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOperation(TypeOfOperationValueStructure):
    """
    Classification of an OPERATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
