from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/faults/v1"
)


@dataclass(kw_only=True)
class DataRefType:
    """
    A reference to the specific field or component within the GBO that
    generated the failure.
    """

    path_name_text: str = field(
        metadata={
            "name": "PathNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/faults/v1",
            "doc": (
                "The pseudo-XPath reference to the specific field or component"
                " within the GBO."
            ),
        }
    )
    path_value_text: str | None = field(
        default=None,
        metadata={
            "name": "PathValueText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/faults/v1",
            "doc": "The value of the field referenced by the Path Name.",
        },
    )
