from __future__ import annotations

from dataclasses import dataclass, field

from .mobility_service_version_structure import MobilityServiceVersionStructure
from .online_service_refs_rel_structure import OnlineServiceRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommonVehicleServiceVersionStructure(MobilityServiceVersionStructure):
    """
    Type for COMMON VEHICLE SERVICE.

    Attributes:
        booking_required: Whether booking is required.
        registration_required: Whether registration is required.
        proposed_by_services: Online services proposing this service,
    """

    class Meta:
        name = "CommonVehicleService_VersionStructure"

    booking_required: bool | None = field(
        default=None,
        metadata={
            "name": "BookingRequired",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    registration_required: bool | None = field(
        default=None,
        metadata={
            "name": "RegistrationRequired",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    proposed_by_services: OnlineServiceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "proposedByServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
