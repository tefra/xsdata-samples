from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ContactTypeEnum1(StrEnum):
    OPERATOR = "operator"
    OWNER = "owner"
    EMERGENCY_CONTACT = "emergencyContact"
    SECURITY_SERVICE = "securityService"
    CUSTOMER_SERVICE = "customerService"
    PROPERTY_MANAGER = "propertyManager"
    RESERVATION_SERVICE = "reservationService"
    RESPONSIBLE_AUTHORITY = "responsibleAuthority"
    SERVICE_PARTNER = "servicePartner"
    EXTENDED = "_extended"
