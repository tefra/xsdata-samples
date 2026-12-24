from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.organisation_authority_time_slice import (
    OrganisationAuthorityTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OrganisationAuthorityTimeSlicePropertyType:
    organisation_authority_time_slice: OrganisationAuthorityTimeSlice = field(
        metadata={
            "name": "OrganisationAuthorityTimeSlice",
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
