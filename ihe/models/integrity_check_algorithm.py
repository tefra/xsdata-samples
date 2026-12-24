from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class IntegrityCheckAlgorithm(StrEnum):
    """
    vocSet: T17385 (C-0-T17385-cpt).
    """

    SHA_1 = "SHA-1"
    SHA_256 = "SHA-256"
