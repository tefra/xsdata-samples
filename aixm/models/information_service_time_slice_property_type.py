from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.information_service_time_slice import (
    InformationServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InformationServiceTimeSlicePropertyType:
    information_service_time_slice: InformationServiceTimeSlice = field(
        metadata={
            "name": "InformationServiceTimeSlice",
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
