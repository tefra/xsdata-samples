from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.boolean_list import BooleanList
from aixm.models.category_list import CategoryList
from aixm.models.count_list import CountList
from aixm.models.data_block import DataBlock
from aixm.models.file import File
from aixm.models.quantity_list import QuantityList
from aixm.models.value_array_property_type import ValueArray

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class RangeSetType:
    choice: list[
        ValueArray
        | QuantityList
        | CountList
        | CategoryList
        | BooleanList
        | DataBlock
        | File
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ValueArray",
                    "type": ValueArray,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "QuantityList",
                    "type": QuantityList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountList",
                    "type": CountList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryList",
                    "type": CategoryList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BooleanList",
                    "type": BooleanList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DataBlock",
                    "type": DataBlock,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "File",
                    "type": File,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "min_occurs": 1,
        },
    )
