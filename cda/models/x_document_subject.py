from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XDocumentSubject(StrEnum):
    """
    abstDomain: V19368 (C-0-D11555-V13940-V19368-cpt).
    """

    PAT = "PAT"
    PRS = "PRS"
