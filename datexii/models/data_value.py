from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.computation_method_enum_1 import ComputationMethodEnum1
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class DataValue:
    data_error: bool | None = field(
        default=None,
        metadata={
            "name": "dataError",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    reason_for_data_error: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "reasonForDataError",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    data_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dataValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    accuracy: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    computational_method: ComputationMethodEnum1 | None = field(
        default=None,
        metadata={
            "name": "computationalMethod",
            "type": "Attribute",
        },
    )
    number_of_incomplete_inputs: int | None = field(
        default=None,
        metadata={
            "name": "numberOfIncompleteInputs",
            "type": "Attribute",
        },
    )
    number_of_input_values_used: int | None = field(
        default=None,
        metadata={
            "name": "numberOfInputValuesUsed",
            "type": "Attribute",
        },
    )
    smoothing_factor: float | None = field(
        default=None,
        metadata={
            "name": "smoothingFactor",
            "type": "Attribute",
        },
    )
    standard_deviation: float | None = field(
        default=None,
        metadata={
            "name": "standardDeviation",
            "type": "Attribute",
        },
    )
    supplier_calculated_data_quality: float | None = field(
        default=None,
        metadata={
            "name": "supplierCalculatedDataQuality",
            "type": "Attribute",
        },
    )
