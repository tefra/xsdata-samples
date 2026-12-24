from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.apron_element_time_slice import ApronElementTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronElementTimeSlicePropertyType:
    apron_element_time_slice: ApronElementTimeSlice = field(
        metadata={
            "name": "ApronElementTimeSlice",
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
