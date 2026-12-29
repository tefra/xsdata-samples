from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_organisation_part_value_structure import (
    TypeOfOrganisationPartValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOrganisationPart(TypeOfOrganisationPartValueStructure):
    """
    Classification of an ORGANISATION PART.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
