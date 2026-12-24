from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class ErrorType:
    class Meta:
        name = "errorType"

    message: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    class_value: list[str] = field(
        default_factory=list,
        metadata={
            "name": "class",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    cause: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    test_result: object | None = field(
        default=None,
        metadata={
            "name": "testResult",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    status: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
