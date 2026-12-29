from __future__ import annotations

from dataclasses import dataclass, field

from .mode_of_operation_value_structure import ModeOfOperationValueStructure
from .personal_operation_type_enumeration import (
    PersonalOperationTypeEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PersonalModeOfOperationValueStructure(ModeOfOperationValueStructure):
    """
    Type for a PERSONAL MODE OF OPERATION.

    Attributes:
        personal_operation_type: Allowed values for PERSONAL MODE OF
            OPERATION.
    """

    class Meta:
        name = "PersonalModeOfOperation_ValueStructure"

    personal_operation_type: PersonalOperationTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PersonalOperationType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
