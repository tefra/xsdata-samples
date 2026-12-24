from __future__ import annotations

from dataclasses import dataclass

from aixm.models.tacantime_slice_type import TacantimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TacantimeSlice(TacantimeSliceType):
    class Meta:
        name = "TACANTimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"
