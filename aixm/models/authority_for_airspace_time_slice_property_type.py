from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.authority_for_airspace_time_slice import (
    AuthorityForAirspaceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForAirspaceTimeSlicePropertyType:
    authority_for_airspace_time_slice: AuthorityForAirspaceTimeSlice = field(
        metadata={
            "name": "AuthorityForAirspaceTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
