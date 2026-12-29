from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .passenger_equipment_version_structure import (
    PassengerEquipmentVersionStructure,
)
from .payment_method_enumeration import PaymentMethodEnumeration
from .queue_management_enumeration import QueueManagementEnumeration
from .scope_of_ticket_enumeration import ScopeOfTicketEnumeration
from .ticket_type_enumeration import TicketTypeEnumeration
from .ticketing_facility_list import TicketingFacilityList
from .ticketing_service_facility_list import TicketingServiceFacilityList

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TicketingEquipmentVersionStructure(PassengerEquipmentVersionStructure):
    """
    Type for a TICKETING EQUIPMENT.

    Attributes:
        vehicle_modes: PT MODEs for which ticketing services apply.
        ticket_machines: Whether there are ticket machines.
        number_of_machines: Number of ticket machines.
        height_of_machine_interface: Height of the ticket machine
            interface. +v1.1
        ticketing_facility_list:
        ticketing_service_facility_list:
        ticket_office: Whether there is a distinct ticket office.
        ticket_counter: Whether there is a ticket counter.
        number_of_tills: Number of ticket windows.
        queue_management: Queue management.
        payment_methods: Payment methods allowed.
        ticket_types_available: Types of Ticket available.
        scope_of_tickets_available: Scope of Ticket available.
        low_counter_access: Whether there is a low counter for
            accessibility.
        height_of_low_counter: Height of counter for accessibility.
        induction_loops: Whether there are induction loops.
        tactile_interface_available: Indicates whether there is a
            tactile interface +v1.1.
        audio_interface_available: Indicates whether there is an
            accessible audio interface (allowing a use closed eyes).
            +v1.1
        disabled_priority: Indicates a priority access for disabled
            (no-queue). +v1.1
        wheelchair_suitable: Indicates whether equipment may be used
            while seated in a wheelchair. +v1.1
    """

    class Meta:
        name = "TicketingEquipment_VersionStructure"

    vehicle_modes: Sequence[AllPublicTransportModesEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    ticket_machines: bool | None = field(
        default=None,
        metadata={
            "name": "TicketMachines",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_machines: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfMachines",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height_of_machine_interface: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeightOfMachineInterface",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ticketing_facility_list: TicketingFacilityList | None = field(
        default=None,
        metadata={
            "name": "TicketingFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ticketing_service_facility_list: TicketingServiceFacilityList | None = (
        field(
            default=None,
            metadata={
                "name": "TicketingServiceFacilityList",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    ticket_office: bool | None = field(
        default=None,
        metadata={
            "name": "TicketOffice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ticket_counter: bool | None = field(
        default=None,
        metadata={
            "name": "TicketCounter",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_tills: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfTills",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    queue_management: QueueManagementEnumeration | None = field(
        default=None,
        metadata={
            "name": "QueueManagement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    ticket_types_available: Sequence[TicketTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "TicketTypesAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    scope_of_tickets_available: Sequence[ScopeOfTicketEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ScopeOfTicketsAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    low_counter_access: bool | None = field(
        default=None,
        metadata={
            "name": "LowCounterAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height_of_low_counter: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeightOfLowCounter",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    induction_loops: bool | None = field(
        default=None,
        metadata={
            "name": "InductionLoops",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_interface_available: bool | None = field(
        default=None,
        metadata={
            "name": "TactileInterfaceAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    audio_interface_available: bool | None = field(
        default=None,
        metadata={
            "name": "AudioInterfaceAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    disabled_priority: bool | None = field(
        default=None,
        metadata={
            "name": "DisabledPriority",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_suitable: bool | None = field(
        default=None,
        metadata={
            "name": "WheelchairSuitable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
