from __future__ import annotations

from dataclasses import dataclass

from aixm.models.organisation_authority_type import OrganisationAuthorityType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OrganisationAuthority(OrganisationAuthorityType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
