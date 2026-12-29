from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.noisbn_reason import (
    NoisbnReason,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Noisbn:
    """
    Identifies books or conference proceedings that have no ISBN assigned.
    """

    class Meta:
        name = "noisbn"
        namespace = "http://www.crossref.org/schema/5.5.0"

    reason: NoisbnReason = field(
        metadata={
            "type": "Attribute",
        }
    )
