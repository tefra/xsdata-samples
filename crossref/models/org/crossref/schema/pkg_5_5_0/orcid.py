from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Orcid:
    """
    The ORCID iD for an author.
    """

    class Meta:
        name = "ORCID"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "pattern": r"^(?:https?://orcid.org/[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[X0-9]{1})$",
        }
    )
    authenticated: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
