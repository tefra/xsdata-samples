from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .compatible_equipment_refs_rel_structure import (
    CompatibleEquipmentRefsRelStructure,
)
from .current_type_enumeration import CurrentTypeEnumeration
from .plug_type_enumeration import PlugTypeEnumeration
from .power_coupling_type_enumeration import PowerCouplingTypeEnumeration
from .type_of_plug_ref import TypeOfPlugRef
from .vehicle_equipment_profile_version_structure import (
    VehicleEquipmentProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingEquipmentProfileVersionStructure(
    VehicleEquipmentProfileVersionStructure
):
    """
    Type for a RECHARGING EQUIPMENT PROFILE.

    Attributes:
        power_coupling_type: Type of coupling. See allowed values.
        plug_type: Type of Plug. See allowed values.
        type_of_plug_ref:
        current_type: Type of current. See allowed values.
        charging_voltage: Charging voltage in volts.
        maximum_charging_power: Maximum charging power in watts,
            determining how long charging will take.
        preparation_duration: Typical time period needed to set up the
            charging process.
        finalisation_duration: Normal time to decouple after charging.
        compatible_with: Compatible equipment. +V2.0
    """

    class Meta:
        name = "RechargingEquipmentProfile_VersionStructure"

    power_coupling_type: PowerCouplingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PowerCouplingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    plug_type: PlugTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PlugType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_plug_ref: TypeOfPlugRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfPlugRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    current_type: CurrentTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "CurrentType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    charging_voltage: Decimal | None = field(
        default=None,
        metadata={
            "name": "ChargingVoltage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_charging_power: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumChargingPower",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    preparation_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreparationDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    finalisation_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FinalisationDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    compatible_with: CompatibleEquipmentRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "compatibleWith",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
