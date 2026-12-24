from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ndbtime_slice_type import NdbtimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NdbtimeSlice(NdbtimeSliceType):
    class Meta:
        name = "NDBTimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
