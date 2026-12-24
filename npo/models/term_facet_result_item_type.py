from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.facet_result_item import FacetResultItem

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class TermFacetResultItemType(FacetResultItem):
    class Meta:
        name = "termFacetResultItemType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    value: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    count: int | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        }
    )
