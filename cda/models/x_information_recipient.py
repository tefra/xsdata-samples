from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XInformationRecipient(StrEnum):
    """
    abstDomain: V19366 (C-0-D10901-V19366-cpt).
    """

    PRCP = "PRCP"
    TRC = "TRC"
