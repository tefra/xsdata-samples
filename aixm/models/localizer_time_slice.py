from __future__ import annotations

from dataclasses import dataclass

from aixm.models.localizer_time_slice_type import LocalizerTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LocalizerTimeSlice(LocalizerTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
