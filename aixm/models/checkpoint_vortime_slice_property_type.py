from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.checkpoint_vortime_slice import CheckpointVortimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointVortimeSlicePropertyType:
    class Meta:
        name = "CheckpointVORTimeSlicePropertyType"

    checkpoint_vortime_slice: CheckpointVortimeSlice = field(
        metadata={
            "name": "CheckpointVORTimeSlice",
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
