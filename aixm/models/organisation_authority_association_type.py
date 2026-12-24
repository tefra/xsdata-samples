from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_organisation_hierarchy_type import (
    CodeOrganisationHierarchyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OrganisationAuthorityAssociationType(AbstractAixmobjectType):
    type_value: CodeOrganisationHierarchyType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    the_organisation_authority: OrganisationAuthorityPropertyType | None = (
        field(
            default=None,
            metadata={
                "name": "theOrganisationAuthority",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            },
        )
    )
    extension: list[OrganisationAuthorityAssociationType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
