from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_level_column_time_slice_type import (
    StandardLevelColumnTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelColumnTimeSlice(StandardLevelColumnTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
