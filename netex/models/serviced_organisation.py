from __future__ import annotations

from dataclasses import dataclass, field

from .serviced_organisation_version_structure import (
    ServicedOrganisationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServicedOrganisation(ServicedOrganisationVersionStructure):
    """
    ORGANISATION for which Service is provided, e.g. school college.

    Attributes:
        id: Identifier of SERVICED ORGANISATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
