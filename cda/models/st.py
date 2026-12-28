from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from cda.models.binary_data_encoding import BinaryDataEncoding
from cda.models.ed import Ed

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class St(Ed):
    """
    The character string data type stands for text data, primarily intended
    for machine processing (e.g., sorting, querying, indexing, etc.) Used
    for names, symbols, and formal expressions.
    """

    class Meta:
        name = "ST"

    representation: BinaryDataEncoding = field(
        init=False,
        default=BinaryDataEncoding.TXT,
        metadata={
            "type": "Attribute",
        },
    )
    media_type: str = field(
        init=False,
        default="text/plain",
        metadata={
            "name": "mediaType",
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
    compression: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    integrity_check: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    integrity_check_algorithm: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
