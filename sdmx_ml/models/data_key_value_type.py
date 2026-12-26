from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from sdmx_ml.models.member_selection_type import MemberSelectionType
from sdmx_ml.models.simple_key_value_type import SimpleKeyValueType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class DataKeyValueType(MemberSelectionType):
    """
    DataKeyValueType is a type for providing one or more dimension values
    for the purpose of defining a distinct data key.
    """

    value_or_time_range: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    value: tuple[SimpleKeyValueType, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Value",
            "type": "Element",
            "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
            "min_occurs": 1,
        },
    )
    include: bool = field(
        init=False,
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    valid_from: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    valid_to: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
