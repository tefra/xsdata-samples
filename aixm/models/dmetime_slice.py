from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dmetime_slice_type import DmetimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DmetimeSlice(DmetimeSliceType):
    class Meta:
        name = "DMETimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
