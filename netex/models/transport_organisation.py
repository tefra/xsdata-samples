from __future__ import annotations

from dataclasses import dataclass, field

from .transport_organisation_version_structure import (
    TransportOrganisationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportOrganisation(TransportOrganisationVersionStructure):
    """
    A company providing transport services.

    Attributes:
        id: Identifier of TRANSPORT ORGANISATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
