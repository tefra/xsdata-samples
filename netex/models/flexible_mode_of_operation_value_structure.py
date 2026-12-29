from __future__ import annotations

from dataclasses import dataclass, field

from .conventional_mode_of_operation_value_structure import (
    ConventionalModeOfOperationValueStructure,
)
from .flexible_operation_type_enumeration import (
    FlexibleOperationTypeEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleModeOfOperationValueStructure(
    ConventionalModeOfOperationValueStructure
):
    """
    Type for a FLEXIBLE MODE OF OPERATION.

    Attributes:
        flexible_operation_type: Allowed values for FLEXIBLE MODE OF
            OPERATION.
    """

    class Meta:
        name = "FlexibleModeOfOperation_ValueStructure"

    flexible_operation_type: FlexibleOperationTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FlexibleOperationType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
