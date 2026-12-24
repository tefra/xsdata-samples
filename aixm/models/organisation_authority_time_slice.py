from __future__ import annotations

from dataclasses import dataclass

from aixm.models.organisation_authority_time_slice_type import (
    OrganisationAuthorityTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OrganisationAuthorityTimeSlice(OrganisationAuthorityTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
