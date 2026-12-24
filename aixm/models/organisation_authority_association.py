from __future__ import annotations

from dataclasses import dataclass

from aixm.models.organisation_authority_association_type import (
    OrganisationAuthorityAssociationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OrganisationAuthorityAssociation(OrganisationAuthorityAssociationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
