from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StakeholderRoleTypeEnumeration(StrEnum):
    """
    Allowed values for stakeholder roles.

    Attributes:
        PLANNING:
        OPERATION:
        CONTROL:
        RESERVATION:
        ENTITY_LEGAL_OWNERSHIP:
        FARE_MANAGEMENT:
        FINANCING:
        SECURITY_MANAGEMENT:
        CUSTOMER_SERVICE:
        DATA_REGISTRAR:
        TENANT:
        FACILITY_MANAGEMENT:
        LESSOR:
        OTHER:
        PLANNING_1:
        OPERATION_1:
        CONTROL_1:
        RESERVATION_1:
        ENTITY_LEGAL_OWNERSHIP_1:
        FARE_MANAGEMENT_1:
        FINANCING_1: +v1.2.2
        SECURITY_MANAGEMENT_1:
        CUSTOMER_SERVICE_1: +v1.2.2
        DATA_REGISTRAR_1:
        TENANT_1:
        FACILITY_MANAGEMENT_1:
        LESSOR_1:
        OTHER_1:
    """

    PLANNING = "planning"
    OPERATION = "operation"
    CONTROL = "control"
    RESERVATION = "reservation"
    ENTITY_LEGAL_OWNERSHIP = "entityLegalOwnership"
    FARE_MANAGEMENT = "fareManagement"
    FINANCING = "financing"
    SECURITY_MANAGEMENT = "securityManagement"
    CUSTOMER_SERVICE = "customerService"
    DATA_REGISTRAR = "dataRegistrar"
    TENANT = "tenant"
    FACILITY_MANAGEMENT = "facilityManagement"
    LESSOR = "lessor"
    OTHER = "other"
    PLANNING_1 = "Planning"
    OPERATION_1 = "Operation"
    CONTROL_1 = "Control"
    RESERVATION_1 = "Reservation"
    ENTITY_LEGAL_OWNERSHIP_1 = "EntityLegalOwnership"
    FARE_MANAGEMENT_1 = "FareManagement"
    FINANCING_1 = "Financing"
    SECURITY_MANAGEMENT_1 = "SecurityManagement"
    CUSTOMER_SERVICE_1 = "CustomerService"
    DATA_REGISTRAR_1 = "DataRegistrar"
    TENANT_1 = "Tenant"
    FACILITY_MANAGEMENT_1 = "FacilityManagement"
    LESSOR_1 = "Lessor"
    OTHER_1 = "Other"
