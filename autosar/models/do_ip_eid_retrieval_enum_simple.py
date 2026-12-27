from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DoIpEidRetrievalEnumSimple(StrEnum):
    """
    :cvar EID_USE_API: API DiagnosticDoIPEntityIdentification is used to
        retrieve eid
    :cvar EID_USE_CONFIG_VALUE: eid is configured manually by
        DoIpFunctionalClusterDesign.eid.
    :cvar EID_USE_MAC: MAC of the network interface is used as eid
    """

    EID_USE_API = "EID-USE-API"
    EID_USE_CONFIG_VALUE = "EID-USE-CONFIG-VALUE"
    EID_USE_MAC = "EID-USE-MAC"
