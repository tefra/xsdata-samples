from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class BaseComponentType:
    """
    Base type for all business objects and components.
    """

    action_code: str | None = field(
        default=None,
        metadata={
            "name": "actionCode",
            "type": "Attribute",
            "doc": (
                "The @actionCode attribute is used within a modification "
                "operation to indicate the action (add, update, delete) "
                "intended on a component."
            ),
        },
    )
