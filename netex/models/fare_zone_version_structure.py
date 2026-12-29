from __future__ import annotations

from dataclasses import dataclass, field

from .authority_ref import AuthorityRef
from .fare_sections_rel_structure import FareSectionsRelStructure
from .fare_zone_ref_structure import FareZoneRefStructure
from .fare_zone_refs_rel_structure import FareZoneRefsRelStructure
from .group_of_operators_ref import GroupOfOperatorsRef
from .operator_ref import OperatorRef
from .scoping_method_enumeration import ScopingMethodEnumeration
from .tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from .tariff_zone_version_structure import TariffZoneVersionStructure
from .zone_topology_enumeration import ZoneTopologyEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareZoneVersionStructure(TariffZoneVersionStructure):
    """
    Type for a FARE ZONE.

    Attributes:
        parent_fare_zone_ref: Parent FARE ZONE that contains this ZONE.
        zone_topology: Classification of zone topology.
        scoping_method: Indication of how member stops of a FARE ZONE
            are specified (ExplicitStops, ImplicitSpatialProjection etc)
            . Default is ExplicitStops
        transport_organisation_ref:
        group_of_operators_ref:
        fare_sections: FARE SECTIONS in FARE ZONE.
        contains: Other fare zone that are wholly included in the FARE
            ZONE.
        neighbours: Adjacent FARE ZONEs.
    """

    class Meta:
        name = "FareZone_VersionStructure"

    parent_fare_zone_ref: FareZoneRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentFareZoneRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    zone_topology: ZoneTopologyEnumeration | None = field(
        default=None,
        metadata={
            "name": "ZoneTopology",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    scoping_method: ScopingMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "ScopingMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "explicitStops",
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
    group_of_operators_ref: GroupOfOperatorsRef | None = field(
        default=None,
        metadata={
            "name": "GroupOfOperatorsRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_sections: FareSectionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "fareSections",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contains: TariffZoneRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    neighbours: FareZoneRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
