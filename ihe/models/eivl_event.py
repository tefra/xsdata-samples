from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ihe.models.cd import Ce

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EivlEvent(Ce):
    """
    A code for a common (periodical) activity of daily living based on
    which the event related periodic interval is specified.

    Parameters
    ----------
    qualifier
    original_text
        The text or phrase used as the basis for the coding.
    translation
        A set of other concept descriptors that translate this concept
        descriptor into other code systems.
    code_system
    code_system_name
    """

    class Meta:
        name = "EIVL.event"

    qualifier: Any = field(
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
    translation: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    code_system: str = field(
        init=False,
        default="2.16.840.1.113883.5.139",
        metadata={
            "name": "codeSystem",
            "type": "Attribute",
            "pattern": r"^(?:[0-2](\.(0|[1-9][0-9]*))*|[0-9a-zA-Z]{8}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{12}|[A-Za-z][A-Za-z0-9\-]*)$",
        },
    )
    code_system_name: str = field(
        init=False,
        default="TimingEvent",
        metadata={
            "name": "codeSystemName",
            "type": "Attribute",
            "min_length": 1,
        },
    )
