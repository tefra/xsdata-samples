from __future__ import annotations

from dataclasses import dataclass, field

from .authority_ref import AuthorityRef
from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .operator_ref import OperatorRef
from .transport_type_refs_rel_structure import TransportTypeRefsRelStructure
from .type_of_fleet_ref import TypeOfFleetRef
from .vehicles_rel_structure import VehiclesRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FleetVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for a FLEET.

    Attributes:
        members: VEHICLEs in FLEET,
        transport_organisation_ref:
        type_of_fleet_ref:
        transport_types: VEHICLE TYPEs used in FLEET..
    """

    class Meta:
        name = "Fleet_VersionStructure"

    members: VehiclesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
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
    type_of_fleet_ref: TypeOfFleetRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfFleetRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_types: TransportTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "transportTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
