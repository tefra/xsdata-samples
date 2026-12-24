from __future__ import annotations

from dataclasses import dataclass

from aixm.models.information_service_time_slice_type import (
    InformationServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InformationServiceTimeSlice(InformationServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
