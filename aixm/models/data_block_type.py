from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.double_or_nil_reason_tuple_list import (
    DoubleOrNilReasonTupleList,
)
from aixm.models.range_parameters import RangeParameters
from aixm.models.tuple_list import TupleList

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DataBlockType:
    range_parameters: RangeParameters = field(
        metadata={
            "name": "rangeParameters",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    tuple_list_or_double_or_nil_reason_tuple_list: (
        TupleList | DoubleOrNilReasonTupleList | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tupleList",
                    "type": TupleList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "doubleOrNilReasonTupleList",
                    "type": DoubleOrNilReasonTupleList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
