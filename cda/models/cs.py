from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from cda.models.cd import Cv

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Cs(Cv):
    """
    Coded data, consists of a code, display name, code system, and original
    text.

    Used when a single code value must be sent.

    :ivar qualifier:
    :ivar translation:
    :ivar original_text: The text or phrase used as the basis for the
        coding.
    :ivar code_system:
    :ivar code_system_name:
    :ivar code_system_version:
    :ivar display_name:
    """

    class Meta:
        name = "CS"

    qualifier: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    translation: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    original_text: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    code_system: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    code_system_name: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    code_system_version: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    display_name: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
