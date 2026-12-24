from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.organisation_authority_association import (
    OrganisationAuthorityAssociation,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OrganisationAuthorityAssociationPropertyType(AbstractAixmpropertyType):
    organisation_authority_association: OrganisationAuthorityAssociation = (
        field(
            metadata={
                "name": "OrganisationAuthorityAssociation",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
