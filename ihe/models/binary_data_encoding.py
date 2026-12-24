from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class BinaryDataEncoding(StrEnum):
    B64 = "B64"
    TXT = "TXT"
