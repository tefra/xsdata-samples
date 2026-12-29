from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .car_model_profile_ref import CarModelProfileRef
from .compound_train_ref import CompoundTrainRef
from .contact_structure import ContactStructure
from .cycle_model_profile_ref import CycleModelProfileRef
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .powered_train_ref import PoweredTrainRef
from .simple_vehicle_type_ref import SimpleVehicleTypeRef
from .train_ref import TrainRef
from .transport_type_ref import TransportTypeRef
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_equipment_profile_refs_rel_structure import (
    VehicleEquipmentProfileRefsRelStructure,
)
from .vehicle_type_ref import VehicleTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleModelVersionStructure(DataManagedObjectStructure):
    """
    Type for a VEHICLE MODEL.

    Attributes:
        name: Name of VEHICLE MODEL.
        description: Description of VEHICLE MODEL.
        manufacturer: Manufacturer of VEHICLE MODEL.
        transport_type_ref_or_vehicle_type_ref_or_train_ref:
        range: Range when fully fuelled or charged. +v2.0
        full_charge: Energy required for a full charge. +v2.0
        equipment_profiles: Equipment profiles associated with model.
            +v1.2.2
        vehicle_model_profile_ref:
        customer_service_contact_details: Especially very large vehicles
            and also some ALTERNATIVE MODE OF OPERATION offers need the
            possibility to contact the VEHICLE directly.
    """

    class Meta:
        name = "VehicleModel_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    manufacturer: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Manufacturer",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_type_ref_or_vehicle_type_ref_or_train_ref: (
        SimpleVehicleTypeRef
        | CompoundTrainRef
        | UnpoweredTrainRef
        | PoweredTrainRef
        | TrainRef
        | VehicleTypeRef
        | TransportTypeRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SimpleVehicleTypeRef",
                    "type": SimpleVehicleTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CompoundTrainRef",
                    "type": CompoundTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UnpoweredTrainRef",
                    "type": UnpoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PoweredTrainRef",
                    "type": PoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleTypeRef",
                    "type": VehicleTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TransportTypeRef",
                    "type": TransportTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    range: Decimal | None = field(
        default=None,
        metadata={
            "name": "Range",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    full_charge: Decimal | None = field(
        default=None,
        metadata={
            "name": "FullCharge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    equipment_profiles: VehicleEquipmentProfileRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "equipmentProfiles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_model_profile_ref: (
        CycleModelProfileRef | CarModelProfileRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CycleModelProfileRef",
                    "type": CycleModelProfileRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CarModelProfileRef",
                    "type": CarModelProfileRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    customer_service_contact_details: ContactStructure | None = field(
        default=None,
        metadata={
            "name": "CustomerServiceContactDetails",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
