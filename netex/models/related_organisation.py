from __future__ import annotations

from dataclasses import dataclass, field

from .related_organisation_version_structure import (
    RelatedOrganisationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RelatedOrganisation(RelatedOrganisationVersionStructure):
    """
    A formal relationship with another ORGANISATION. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
