from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.multilingual_string_value import MultilingualStringValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class MultilingualString:
    values: MultilingualString.Values = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )

    @dataclass(kw_only=True)
    class Values:
        value: list[MultilingualStringValue] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
                "min_occurs": 1,
            },
        )
