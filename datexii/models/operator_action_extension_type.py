from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.operator_action_extended_tmplan import (
    OperatorActionExtendedTmplan,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class OperatorActionExtensionType:
    class Meta:
        name = "_OperatorActionExtensionType"

    operator_action_extended_tmplan: OperatorActionExtendedTmplan | None = (
        field(
            default=None,
            metadata={
                "name": "operatorActionExtendedTmplan",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/situation",
            },
        )
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
