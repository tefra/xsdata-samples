from __future__ import annotations

from dataclasses import dataclass, field

from .activated_equipments_in_frame_rel_structure import (
    ActivatedEquipmentsInFrameRelStructure,
)
from .activation_links_in_frame_rel_structure import (
    ActivationLinksInFrameRelStructure,
)
from .activation_points_in_frame_rel_structure import (
    ActivationPointsInFrameRelStructure,
)
from .common_version_frame_structure import CommonVersionFrameStructure
from .crew_bases_in_frame_rel_structure import CrewBasesInFrameRelStructure
from .garages_in_frame_rel_structure import GaragesInFrameRelStructure
from .infrastructure_elements_in_frame_rel_structure import (
    InfrastructureElementsInFrameRelStructure,
)
from .infrastructure_junctions_in_frame_rel_structure import (
    InfrastructureJunctionsInFrameRelStructure,
)
from .network_restrictions_in_frame_rel_structure import (
    NetworkRestrictionsInFrameRelStructure,
)
from .relief_points_in_frame_rel_structure import (
    ReliefPointsInFrameRelStructure,
)
from .spatial_features_in_frame_rel_structure import (
    SpatialFeaturesInFrameRelStructure,
)
from .traffic_control_points_in_frame_rel_structure import (
    TrafficControlPointsInFrameRelStructure,
)
from .vehicle_types_in_frame_rel_structure import (
    VehicleTypesInFrameRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InfrastructureVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for an INFRASTRUCTURE FRAME.

    Attributes:
        meetings_restricted: Default sense for MEETING RESTRICTIONs in
            frame. If 'true', meetings at all points are restricted
            unless explicitly permitted, If 'false', meetings at all
            points are allowed, unless explicitly forbidden by a MEETING
            RESTRICTION. Default is 'false'.
        restricted_manoeuvres: Default sense for RESTRICTED MANOEUVRE in
            frame. If 'true', manoeuvres at all points are restricted
            unless explicitly permitted, If 'false', meeting at all
            points is allowed, unless explicitly forbidden by a
            RESTRICTED MANOEUVRE. Default is 'false'.
        overtaking_possibilities_restricted: Default sense for
            OVERTAKING POSSIBILITY restrictions in frame. If true,
            overtaking at all points is restricted unless explicitly
            permitted, If 'false', meeting at all points is allowed,
            unless explicitly forbidden by an OVERTAKING POSSIBILITY.
            Default is 'false'.
        spatial_features: TARIFF ZONEs in frame.
        junctions: Junctions in Network in frame.
        elements: Elements (links) in Network in frame.
        restrictions: restrictions on network.
        crew_bases: Vehicle and CREW POINTs in frame.
        garages: Vehicle and CREW POINTs in frame.
        vehicle_and_crew_points: Vehicle and CREW POINTs in frame.
        traffic_control_points: points in frame.
        activation_points: points in frame.
        activation_links: links in frame.
        activated_equipments: equipment in frame.
        vehicle_types: VEHICLE TYPEs in frame.
    """

    class Meta:
        name = "Infrastructure_VersionFrameStructure"

    meetings_restricted: bool | None = field(
        default=None,
        metadata={
            "name": "MeetingsRestricted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    restricted_manoeuvres: bool | None = field(
        default=None,
        metadata={
            "name": "RestrictedManoeuvres",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    overtaking_possibilities_restricted: bool | None = field(
        default=None,
        metadata={
            "name": "OvertakingPossibilitiesRestricted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    spatial_features: SpatialFeaturesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "spatialFeatures",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    junctions: InfrastructureJunctionsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    elements: InfrastructureElementsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    restrictions: NetworkRestrictionsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    crew_bases: CrewBasesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "crewBases",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    garages: GaragesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_and_crew_points: ReliefPointsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleAndCrewPoints",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    traffic_control_points: TrafficControlPointsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "trafficControlPoints",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    activation_points: ActivationPointsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "activationPoints",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    activation_links: ActivationLinksInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "activationLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    activated_equipments: ActivatedEquipmentsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "activatedEquipments",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    vehicle_types: VehicleTypesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
