from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XDocumentSubject(StrEnum):
    """
    abstDomain: A19368 (C-0-T11555-A19368-cpt).
    """

    PAT = "PAT"
    PRS = "PRS"
