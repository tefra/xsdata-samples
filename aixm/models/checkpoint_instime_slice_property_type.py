from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.checkpoint_instime_slice import CheckpointInstimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointInstimeSlicePropertyType:
    class Meta:
        name = "CheckpointINSTimeSlicePropertyType"

    checkpoint_instime_slice: CheckpointInstimeSlice = field(
        metadata={
            "name": "CheckpointINSTimeSlice",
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
