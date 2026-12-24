from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_level_table_time_slice_type import (
    StandardLevelTableTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelTableTimeSlice(StandardLevelTableTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
