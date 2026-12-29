from __future__ import annotations

from dataclasses import dataclass, field

from .general_organisation_version_structure import (
    GeneralOrganisationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralOrganisation(GeneralOrganisationVersionStructure):
    """
    Any type of GENERAL ORGANISATION.

    Attributes:
        id: Identifier of GENERAL ORGANISATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
