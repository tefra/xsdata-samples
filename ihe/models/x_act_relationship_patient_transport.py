from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipPatientTransport(StrEnum):
    """
    abstDomain: A19005 (C-0-T10317-A19005-cpt).
    """

    ARR = "ARR"
    DEP = "DEP"
