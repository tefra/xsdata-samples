from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxiway_light_system_time_slice_type import (
    TaxiwayLightSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayLightSystemTimeSlice(TaxiwayLightSystemTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
