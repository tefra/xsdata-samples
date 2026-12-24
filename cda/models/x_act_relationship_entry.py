from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipEntry(StrEnum):
    """
    abstDomain: V19446 (C-0-D10317-V19446-cpt).
    """

    COMP = "COMP"
    DRIV = "DRIV"
