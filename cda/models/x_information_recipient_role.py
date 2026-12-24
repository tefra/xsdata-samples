from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XInformationRecipientRole(StrEnum):
    """
    abstDomain: V16772 (C-0-D11555-V13940-V16772-cpt).
    """

    ASSIGNED = "ASSIGNED"
    HLTHCHRT = "HLTHCHRT"
