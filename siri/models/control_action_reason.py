from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_reason_category import (
    ControlActionReasonCategory,
)
from siri.models.type_of_value_structure import TypeOfValueStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionReason:
    """
    Control Action Reason description.
    """

    standard_category: ControlActionReasonCategory = field(
        metadata={
            "name": "StandardCategory",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    custom_category: TypeOfValueStructure | None = field(
        default=None,
        metadata={
            "name": "CustomCategory",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
