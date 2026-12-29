from __future__ import annotations

from dataclasses import dataclass, field

from .organisation_version_structure import OrganisationVersionStructure
from .postal_address_version_structure import PostalAddressVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherOrganisationVersionStructure(OrganisationVersionStructure):
    """
    Type for an OTHER ORGANISATION.

    Attributes:
        address: Address of ORGANISATION.
    """

    class Meta:
        name = "OtherOrganisation_VersionStructure"

    address: PostalAddressVersionStructure | None = field(
        default=None,
        metadata={
            "name": "Address",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
