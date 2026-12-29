from __future__ import annotations

from dataclasses import dataclass

from .organisation_version_structure import OrganisationVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportOrganisationDummy(OrganisationVersionStructure):
    """
    A company providing public transport services.
    """

    class Meta:
        name = "TransportOrganisation_Dummy"
        namespace = "http://www.netex.org.uk/netex"
