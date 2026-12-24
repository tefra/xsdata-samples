from __future__ import annotations

from dataclasses import dataclass

from aixm.models.authority_for_airspace_time_slice_type import (
    AuthorityForAirspaceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForAirspaceTimeSlice(AuthorityForAirspaceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
