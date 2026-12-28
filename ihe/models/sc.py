from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.st import St

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Sc(St):
    """
    An ST that optionally may have a code attached.

    The text must always be present if a code is present. The code is often
    a local code.

    Parameters
    ----------
    code
        The plain code symbol defined by the code system. For example,
        "784.0" is the code symbol of the ICD-9 code "784.0" for headache.
    code_system
        Specifies the code system that defines the code.
    code_system_name
        A common name of the coding system.
    code_system_version
        If applicable, a version descriptor defined specifically for the
        given code system.
    display_name
        A name or title for the code, under which the sending system shows
        the code value to its users.
    """

    class Meta:
        name = "SC"

    code: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
    code_system: str | None = field(
        default=None,
        metadata={
            "name": "codeSystem",
            "type": "Attribute",
            "pattern": r"^(?:[0-2](\.(0|[1-9][0-9]*))*|[0-9a-zA-Z]{8}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{12}|[A-Za-z][A-Za-z0-9\-]*)$",
        },
    )
    code_system_name: str | None = field(
        default=None,
        metadata={
            "name": "codeSystemName",
            "type": "Attribute",
            "min_length": 1,
        },
    )
    code_system_version: str | None = field(
        default=None,
        metadata={
            "name": "codeSystemVersion",
            "type": "Attribute",
            "min_length": 1,
        },
    )
    display_name: str | None = field(
        default=None,
        metadata={
            "name": "displayName",
            "type": "Attribute",
            "min_length": 1,
        },
    )
