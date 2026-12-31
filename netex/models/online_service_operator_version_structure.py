from __future__ import annotations

from dataclasses import dataclass, field

from .country_ref import CountryRef
from .online_service_operator_group_address import (
    OnlineServiceOperatorGroupAddress,
)
from .online_service_refs_rel_structure import OnlineServiceRefsRelStructure
from .organisation_version_structure import OrganisationVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnlineServiceOperatorVersionStructure(OrganisationVersionStructure):
    """
    Type for an ONLINE SERVICE OPERATOR.

    Attributes:
        country_ref:
        address: Address of TRANSPORT ORGANISATION.
        services: ONLINE SERVICES managed by ONLINE OPERATOR.
    """

    class Meta:
        name = "OnlineServiceOperator_VersionStructure"

    country_ref: CountryRef | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    address: OnlineServiceOperatorGroupAddress | None = field(
        default=None,
        metadata={
            "name": "Address",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    services: OnlineServiceRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
