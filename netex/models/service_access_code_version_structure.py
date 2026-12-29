from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .travel_document_version_structure import TravelDocumentVersionStructure
from .vehicle_access_credentials_assignment_ref import (
    VehicleAccessCredentialsAssignmentRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceAccessCodeVersionStructure(TravelDocumentVersionStructure):
    """
    Type for SERVICE ACCESS CODE restricts id.

    Attributes:
        access_code: ACCESS Code value
        expiry_date: Expiry timestamp for code.
        vehicle_access_credentials_assignment_ref:
    """

    class Meta:
        name = "ServiceAccessCode_VersionStructure"

    access_code: str = field(
        metadata={
            "name": "AccessCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    expiry_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpiryDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_access_credentials_assignment_ref: (
        VehicleAccessCredentialsAssignmentRef | None
    ) = field(
        default=None,
        metadata={
            "name": "VehicleAccessCredentialsAssignmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
