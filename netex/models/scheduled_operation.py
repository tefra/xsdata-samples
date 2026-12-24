from __future__ import annotations

from dataclasses import dataclass, field

from .scheduled_mode_of_operation_value_structure import (
    ScheduledModeOfOperationValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ScheduledOperation(ScheduledModeOfOperationValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
