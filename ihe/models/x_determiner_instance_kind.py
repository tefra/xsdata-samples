from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class XDeterminerInstanceKind(StrEnum):
    """
    abstDomain: A19670 (C-0-T10878-A19670-cpt).
    """

    KIND = "KIND"
    QUANTIFIED_KIND = "QUANTIFIED_KIND"
    INSTANCE = "INSTANCE"
