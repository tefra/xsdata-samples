from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XActRelationshipEntry(StrEnum):
    """
    abstDomain: A19446 (C-0-T10317-A19446-cpt).
    """

    COMP = "COMP"
    DRIV = "DRIV"
