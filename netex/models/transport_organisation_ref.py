from __future__ import annotations

from dataclasses import dataclass

from .transport_organisation_ref_structure import (
    TransportOrganisationRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportOrganisationRef(TransportOrganisationRefStructure):
    """
    Reference to a TRANSPORT ORGANISATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
