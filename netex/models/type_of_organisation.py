from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_organisation_value_structure import (
    TypeOfOrganisationValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOrganisation(TypeOfOrganisationValueStructure):
    """
    Classification of an ORGANISATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
