from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from .authority_ref import AuthorityRef
from .car_model_profile_ref import CarModelProfileRef
from .compound_train_ref import CompoundTrainRef
from .contact_ref import ContactRef
from .cycle_model_profile_ref import CycleModelProfileRef
from .entity_in_version_structure import DataManagedObjectStructure
from .equipments_rel_structure import EquipmentsRelStructure
from .multilingual_string import MultilingualString
from .operator_ref import OperatorRef
from .powered_train_ref import PoweredTrainRef
from .private_code import PrivateCode
from .simple_vehicle_type_ref import SimpleVehicleTypeRef
from .train_ref import TrainRef
from .transport_type_ref import TransportTypeRef
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_equipment_profile_refs_rel_structure import (
    VehicleEquipmentProfileRefsRelStructure,
)
from .vehicle_model_ref import VehicleModelRef
from .vehicle_type_ref import VehicleTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleVersionStructure(DataManagedObjectStructure):
    """
    Type for a VEHICLE.

    Attributes:
        name: Name of VEHICLE.
        short_name: Short Name of VEHICLE or item
        description: Description +V1.2.2
        build_date: Build date _V2.0
        chassis_number: Chassis number +V2.0
        registration_number: Registration number of VEHICLE.
        registration_date: Date of registration or commissioning - may
            be used to determine the age of a vehicle.
        operational_number: Operational number of VEHICLE.
        private_code: Private code of the vehicle. DEPRECATED - use
            privateCodes. -v2.0
        transport_organisation_ref:
        contact_ref:
        transport_type_ref_or_vehicle_type_ref_or_train_ref:
        vehicle_model_ref:
        equipment_profiles: Equipment profiles associated with model.
            +v1.2.2
        vehicle_model_profile_ref:
        actual_vehicle_equipments: ACTUAL EQUIPMENT found in VEHICLE.
        monitored: Whether real-time data is available for the VEHICLE
            (this can be the vehicle position, but also the speed,
            charging level, passenger counting, etc.). Overrides the
            corresponding value in VehicleType.
    """

    class Meta:
        name = "Vehicle_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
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
    build_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "BuildDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    chassis_number: str | None = field(
        default=None,
        metadata={
            "name": "ChassisNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    registration_number: str | None = field(
        default=None,
        metadata={
            "name": "RegistrationNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    registration_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "RegistrationDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operational_number: str | None = field(
        default=None,
        metadata={
            "name": "OperationalNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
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
    contact_ref: ContactRef | None = field(
        default=None,
        metadata={
            "name": "ContactRef",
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
    vehicle_model_ref: VehicleModelRef | None = field(
        default=None,
        metadata={
            "name": "VehicleModelRef",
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
    actual_vehicle_equipments: EquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "actualVehicleEquipments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
