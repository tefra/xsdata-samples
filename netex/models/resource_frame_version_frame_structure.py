from __future__ import annotations

from dataclasses import dataclass, field

from .blacklists_in_frame_rel_structure import BlacklistsInFrameRelStructure
from .booking_arrangements_in_frame_rel_structure import (
    BookingArrangementsInFrameRelStructure,
)
from .common_version_frame_structure import CommonVersionFrameStructure
from .contacts_rel_structure import ContactsRelStructure
from .contracts_in_frame_rel_structure import ContractsInFrameRelStructure
from .control_centres_in_frame_rel_structure import (
    ControlCentresInFrameRelStructure,
)
from .data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from .deck_plans_rel_structure import DeckPlansRelStructure
from .equipments_in_frame_rel_structure import EquipmentsInFrameRelStructure
from .group_of_entities_in_frame_rel_structure import (
    GroupOfEntitiesInFrameRelStructure,
)
from .groups_of_operators_in_frame_rel_structure import (
    GroupsOfOperatorsInFrameRelStructure,
)
from .modes_of_operation_rel_structure import ModesOfOperationRelStructure
from .open_modes_rel_structure import OpenModesRelStructure
from .operational_contexts_in_frame_rel_structure import (
    OperationalContextsInFrameRelStructure,
)
from .organisations_in_frame_rel_structure import (
    OrganisationsInFrameRelStructure,
)
from .responsibility_roles_in_frame_rel_structure import (
    ResponsibilityRolesInFrameRelStructure,
)
from .responsibility_sets_in_frame_rel_structure import (
    ResponsibilitySetsInFrameRelStructure,
)
from .rolling_stock_inventories_rel_structure import (
    RollingStockInventoriesRelStructure,
)
from .schematic_maps_in_frame_rel_structure import (
    SchematicMapsInFrameRelStructure,
)
from .service_booking_arrangements_in_frame_rel_structure import (
    ServiceBookingArrangementsInFrameRelStructure,
)
from .service_facility_sets_in_frame_rel_structure import (
    ServiceFacilitySetsInFrameRelStructure,
)
from .site_facility_sets_in_frame_rel_structure import (
    SiteFacilitySetsInFrameRelStructure,
)
from .train_element_types_in_frame_rel_structure import (
    TrainElementTypesInFrameRelStructure,
)
from .types_of_value_in_frame_rel_structure import (
    TypesOfValueInFrameRelStructure,
)
from .vehicle_equipment_profiles_in_frame_rel_structure import (
    VehicleEquipmentProfilesInFrameRelStructure,
)
from .vehicle_model_profiles_in_frame_rel_structure import (
    VehicleModelProfilesInFrameRelStructure,
)
from .vehicle_models_in_frame_rel_structure import (
    VehicleModelsInFrameRelStructure,
)
from .vehicle_types_in_frame_rel_structure import (
    VehicleTypesInFrameRelStructure,
)
from .vehicles_in_frame_rel_structure import VehiclesInFrameRelStructure
from .whitelists_in_frame_rel_structure import WhitelistsInFrameRelStructure
from .zones_in_frame_rel_structure import ZonesInFrameRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResourceFrameVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for a RESOURCE.

    Attributes:
        data_sources: Definitions of DATA SOURCE included in frame.
        responsibility_roles: RESPONSIBILITY roles used in frame. +v2.0
        responsibility_sets: RESPONSIBILITY SETs used in frame.
        contracts: CONTRACTs used in frame. +v2.0
        types_of_value: VALUE SETs and TYPE OF VALUEs in frame.
        contacts: Reusable CONTACTs in frame.
        organisations: ORGANISATIONs in frame.
        groups_of_operators: GROUPs OF OPERATORs in frame.
        operational_contexts: OPERATIONAL CONTEXTs in frame.
        control_centres: CONTROL CENTREs in frame.
        open_modes: OPEN MODES in FRAME. +v1.2.2
        modes_of_operation: MODES OF OPERATION in frame. +v1.2.2
        equipments: EQUIPMENTs in frame.
        site_facility_sets: SITE FACILITY SETs in frame . +v1.2.2
        service_facility_sets: SERVICE FACILITY SETs in frame . +v1.2.2
        vehicle_types: VEHICLE TYPEs in frame.
        vehicle_models: VEHICLE MODELs in frame.
        vehicle_equipment_profiles: VEHICLE EQUIPMENT PROFILEs in frame.
        vehicle_model_profiles: VEHICLE MODEL PROFILEs in frame. +v1.2.2
        train_element_types: TRAIN ELEMENT TYPEs in frame _V2.0 in
            frame.
        vehicles: VEHICLEs in frame.
        rolling_stock_inventories: ROLLING STOCK INVENTORies in frame.
            +v2.0
        deck_plans: A List OF DECK PLANs. +v2.0
        schematic_maps: SCHEMATIC MAP in frame.
        groups_of_entities: GROUPs of ENTITIEs in frame.
        zones: ZONEs in FRAME
        blacklists: BLACK LISTs in FRAME.
        whitelists: WHITE LISTs in FRAME.
        booking_arrangements: BOOKING ARRANGEMENTs in frame +v2.0.
        service_booking_arrangements: SERVICE BOOKING ARRANGEMENT in
            frame. v2.0
    """

    class Meta:
        name = "ResourceFrame_VersionFrameStructure"

    data_sources: DataSourcesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "dataSources",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    responsibility_roles: ResponsibilityRolesInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "responsibilityRoles",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    responsibility_sets: ResponsibilitySetsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "responsibilitySets",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contracts: ContractsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    types_of_value: TypesOfValueInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfValue",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contacts: ContactsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    organisations: OrganisationsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    groups_of_operators: GroupsOfOperatorsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupsOfOperators",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operational_contexts: OperationalContextsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "operationalContexts",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    control_centres: ControlCentresInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "controlCentres",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    open_modes: OpenModesRelStructure | None = field(
        default=None,
        metadata={
            "name": "openModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    modes_of_operation: ModesOfOperationRelStructure | None = field(
        default=None,
        metadata={
            "name": "modesOfOperation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    equipments: EquipmentsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    site_facility_sets: SiteFacilitySetsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "siteFacilitySets",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_facility_sets: ServiceFacilitySetsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "serviceFacilitySets",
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
    vehicle_models: VehicleModelsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleModels",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_equipment_profiles: (
        VehicleEquipmentProfilesInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleEquipmentProfiles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_model_profiles: VehicleModelProfilesInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "vehicleModelProfiles",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    train_element_types: TrainElementTypesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "trainElementTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicles: VehiclesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rolling_stock_inventories: RollingStockInventoriesRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "rollingStockInventories",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    deck_plans: DeckPlansRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckPlans",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    schematic_maps: SchematicMapsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "schematicMaps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    groups_of_entities: GroupOfEntitiesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupsOfEntities",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    zones: ZonesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    blacklists: BlacklistsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    whitelists: WhitelistsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    booking_arrangements: BookingArrangementsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "bookingArrangements",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    service_booking_arrangements: (
        ServiceBookingArrangementsInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "serviceBookingArrangements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
