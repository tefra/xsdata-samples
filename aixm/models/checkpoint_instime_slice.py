from __future__ import annotations

from dataclasses import dataclass

from aixm.models.checkpoint_instime_slice_type import (
    CheckpointInstimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointInstimeSlice(CheckpointInstimeSliceType):
    class Meta:
        name = "CheckpointINSTimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
