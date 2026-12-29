from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_authority_ref_structure_type import (
    NameOfClassAuthorityRefStructureType,
)
from .transport_organisation_ref_structure import (
    TransportOrganisationRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AuthorityRefStructure(TransportOrganisationRefStructure):
    """
    Type for a reference to an AUTHORITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AuthorityRefStructure
    """

    name_of_ref_class: NameOfClassAuthorityRefStructureType = field(
        default=NameOfClassAuthorityRefStructureType.AUTHORITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
