from __future__ import annotations

from dataclasses import dataclass

from ihe.models.en import En

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class On(En):
    """
    A name for an organization.

    A sequence of name parts.
    """

    class Meta:
        name = "ON"
