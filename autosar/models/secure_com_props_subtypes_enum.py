from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SecureComPropsSubtypesEnum(StrEnum):
    DDS_SECURE_COM_PROPS = "DDS-SECURE-COM-PROPS"
    SEC_OC_SECURE_COM_PROPS = "SEC-OC-SECURE-COM-PROPS"
    SECURE_COM_PROPS = "SECURE-COM-PROPS"
    TLS_SECURE_COM_PROPS = "TLS-SECURE-COM-PROPS"
