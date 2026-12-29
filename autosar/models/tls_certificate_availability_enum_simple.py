from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class TlsCertificateAvailabilityEnumSimple(StrEnum):
    """
    :cvar ALWAYS_ENFORCE_TLS_CONNECTION: DoIP is always enforcing TLS
        connection, regardless if a TLS certificate is present or not.
        If this option is selected the ECU supplier has to ensure, that
        a valid TLS certificate is always present.

        Without a TLS certificate no DoIP connection is possible, which
        would mean the ECU cannot be diagnosed via DoIP/UDS.
    :cvar FALLBACK_TO_NON_TLS_CONNECTION: If no valid TLS certificate is
        present, the DoIP will allow a fallback to a non-TLS secured
        connection on DoIP.
    """

    ALWAYS_ENFORCE_TLS_CONNECTION = "ALWAYS-ENFORCE-TLS-CONNECTION"
    FALLBACK_TO_NON_TLS_CONNECTION = "FALLBACK-TO-NON-TLS-CONNECTION"
