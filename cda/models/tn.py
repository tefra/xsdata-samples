from __future__ import annotations

from dataclasses import dataclass

from cda.models.en import En

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Tn(En):
    """
    A restriction of entity name that is effectively a simple string used
    for a simple name for things and places.
    """

    class Meta:
        name = "TN"
