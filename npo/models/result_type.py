from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.total_qualifier import TotalQualifier

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class ResultType:
    class Meta:
        name = "resultType"

    items: ResultType.Items | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    total: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    total_qualifier: TotalQualifier | None = field(
        default=None,
        metadata={
            "name": "totalQualifier",
            "type": "Attribute",
        },
    )
    offset: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    max: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Items:
        item: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "urn:vpro:api:2013",
            },
        )
