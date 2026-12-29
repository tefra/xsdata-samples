from __future__ import annotations

from dataclasses import dataclass

from .vehicle_access_credentials_assignment_version_structure import (
    VehicleAccessCredentialsAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleAccessCredentialsAssignment(
    VehicleAccessCredentialsAssignmentVersionStructure
):
    """
    The allocation of a MEDIUM ACCESS DEVICE to a specific VEHICLE, to
    allow the user (TRANSPORT CUSTOMER) to access the vehicle (typically
    for VEHICLE SHARING or VEHICLE RENTAL).

    This allocation may have validity limitations. +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
