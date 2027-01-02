from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.legal_body_ref_complex_type import LegalBodyRefComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RightsHolderComplexType(LegalBodyRefComplexType):
    """
    Defines information about the person or group of persons, referred to
    as legal body, holding the described right.

    Rights Holder.
    """

    class Meta:
        name = "rightsHolderComplexType"

    sortorder: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
