from __future__ import annotations

from dataclasses import dataclass

from aixm.models.checkpoint_vortime_slice_type import (
    CheckpointVortimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointVortimeSlice(CheckpointVortimeSliceType):
    class Meta:
        name = "CheckpointVORTimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
