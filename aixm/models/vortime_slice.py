from __future__ import annotations

from dataclasses import dataclass

from aixm.models.vortime_slice_type import VortimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VortimeSlice(VortimeSliceType):
    class Meta:
        name = "VORTimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
