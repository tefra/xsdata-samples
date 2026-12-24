from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XDocumentEntrySubject(StrEnum):
    """
    abstDomain: A19367 (C-0-T11555-A19367-cpt).
    """

    PAT = "PAT"
    PRS = "PRS"
    SPEC = "SPEC"
