from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxiway_time_slice_type import TaxiwayTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayTimeSlice(TaxiwayTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
