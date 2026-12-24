from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.unplanned_holding_time_slice import UnplannedHoldingTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnplannedHoldingTimeSlicePropertyType:
    unplanned_holding_time_slice: UnplannedHoldingTimeSlice = field(
        metadata={
            "name": "UnplannedHoldingTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
