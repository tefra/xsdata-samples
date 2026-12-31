from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any as Any_

from ihe.models.any import Any

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class AnynonNull(Any):
    """
    The BooleanNonNull type is used where a Boolean cannot have a null
    value.

    A Boolean value can be either true or false.
    """

    class Meta:
        name = "ANYNonNull"

    null_flavor: Any_ = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
