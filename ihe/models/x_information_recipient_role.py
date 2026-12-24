from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XInformationRecipientRole(StrEnum):
    """
    abstDomain: A16772 (C-0-T11555-A16772-cpt).
    """

    ASSIGNED = "ASSIGNED"
    HLTHCHRT = "HLTHCHRT"
