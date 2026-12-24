from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_navigation_system_checkpoint_type import (
    AbstractNavigationSystemCheckpointType,
)
from aixm.models.checkpoint_instime_slice_property_type import (
    CheckpointInstimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointInstype(AbstractNavigationSystemCheckpointType):
    class Meta:
        name = "CheckpointINSType"

    time_slice: list[CheckpointInstimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
