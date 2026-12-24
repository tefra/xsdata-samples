from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClinicalDocument(StrEnum):
    """
    specDomain: V13948 (C-0-D11527-V13856-V19445-V19442-V18938-V13948-cpt).
    """

    DOCCLIN = "DOCCLIN"
    CDALVLONE = "CDALVLONE"
