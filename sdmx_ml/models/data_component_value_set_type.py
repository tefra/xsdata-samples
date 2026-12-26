from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from sdmx_ml.models.data_component_value_type import DataComponentValueType
from sdmx_ml.models.member_selection_type import MemberSelectionType
from sdmx_ml.models.time_range_value_type import TimeRangeValueType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class DataComponentValueSetType(MemberSelectionType):
    """
    DataComponentValueSetType defines the structure for providing values
    for a data attributes, measures, or metadata attributes.

    If no values are provided, the component is implied to include/excluded
    from the region in which it is defined, with no regard to the value of
    the component. Note that for metadata attributes which occur within
    other metadata attributes, a nested identifier can be provided. For
    example, a value of CONTACT.ADDRESS.STREET refers to the metadata
    attribute with the identifier STREET which exists in the ADDRESS
    metadata attribute in the CONTACT metadata attribute, which is defined
    at the root of the report structure.
    """

    value_or_time_range: tuple[
        DataComponentValueType | TimeRangeValueType, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Value",
                    "type": DataComponentValueType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
                {
                    "name": "TimeRange",
                    "type": TimeRangeValueType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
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
