from __future__ import annotations

from dataclasses import dataclass, field

from .authority_ref import AuthorityRef
from .group_of_lines_version_structure import GroupOfLinesVersionStructure
from .groups_of_lines_in_frame_rel_structure import (
    GroupsOfLinesInFrameRelStructure,
)
from .groups_of_operators_refs_rel_structure import (
    GroupsOfOperatorsRefsRelStructure,
)
from .operator_ref import OperatorRef
from .tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkVersionStructure(GroupOfLinesVersionStructure):
    """
    Type for a NETWORK.

    Attributes:
        transport_organisation_ref:
        groups_of_operators: Groups of OPERATORs AUTHORITies or
            OPERATORS) (in NETWORK.
        groups_of_lines: Groups of LINEs in NETWORK.
        tariff_zones: TARIFF ZONEs in NETWORK.
    """

    class Meta:
        name = "Network_VersionStructure"

    transport_organisation_ref: AuthorityRef | OperatorRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AuthorityRef",
                    "type": AuthorityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    groups_of_operators: GroupsOfOperatorsRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupsOfOperators",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    groups_of_lines: GroupsOfLinesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupsOfLines",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tariff_zones: TariffZoneRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "tariffZones",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
