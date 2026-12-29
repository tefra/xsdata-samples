from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .current_type_enumeration import CurrentTypeEnumeration
from .place_equipment_version_structure import PlaceEquipmentVersionStructure
from .plug_type_enumeration import PlugTypeEnumeration
from .power_coupling_type_enumeration import PowerCouplingTypeEnumeration
from .type_of_plug_ref import TypeOfPlugRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleChargingEquipmentVersionStructure(PlaceEquipmentVersionStructure):
    """
    Type for a VEHICLE CHARGING EQUIPMENT.

    Attributes:
        free_recharging: Whether the charging can be used without a fee.
        reservation_required: Whether reservation is required.
        reservation_url: Type of storage.
        plug_type: Type of Plug supported (fixed choice).
        type_of_plug_ref:
        maximum_power: Maximum charging power of the grid supply [W].
            The sum of the current power of all connected charging
            points cannot exceed this value.
        grid_voltage: Grid Voltage to the equipment.
        current_type: Classification of Current as AC, DC, etc +v2.0
        power_coupling_type: Classification of Power Coupling. +v2.0
    """

    class Meta:
        name = "VehicleChargingEquipment_VersionStructure"

    free_recharging: bool | None = field(
        default=None,
        metadata={
            "name": "FreeRecharging",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    reservation_required: bool | None = field(
        default=None,
        metadata={
            "name": "ReservationRequired",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    reservation_url: str | None = field(
        default=None,
        metadata={
            "name": "ReservationUrl",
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
    maximum_power: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumPower",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    grid_voltage: Decimal | None = field(
        default=None,
        metadata={
            "name": "GridVoltage",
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
    power_coupling_type: PowerCouplingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PowerCouplingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
