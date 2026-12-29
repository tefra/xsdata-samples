from __future__ import annotations

from dataclasses import dataclass, field

from .organisation_version_structure import OrganisationVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Organisation(OrganisationVersionStructure):
    """
    An legally incorporated body associated with any aspect of the
    transport system.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
