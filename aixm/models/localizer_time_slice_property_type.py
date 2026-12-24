from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.localizer_time_slice import LocalizerTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LocalizerTimeSlicePropertyType:
    localizer_time_slice: LocalizerTimeSlice = field(
        metadata={
            "name": "LocalizerTimeSlice",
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
