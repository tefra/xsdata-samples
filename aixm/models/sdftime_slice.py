from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sdftime_slice_type import SdftimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SdftimeSlice(SdftimeSliceType):
    class Meta:
        name = "SDFTimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
