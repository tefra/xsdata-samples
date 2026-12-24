from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.dq_absolute_external_positional_accuracy import (
    DqAbsoluteExternalPositionalAccuracy,
)
from aixm.models.dq_gridded_data_positional_accuracy import (
    DqGriddedDataPositionalAccuracy,
)
from aixm.models.dq_relative_internal_positional_accuracy import (
    DqRelativeInternalPositionalAccuracy,
)
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqPositionalAccuracyPropertyType:
    class Meta:
        name = "DQ_PositionalAccuracy_PropertyType"

    dq_absolute_external_positional_accuracy_or_dq_gridded_data_positional_accuracy_or_dq_relative_internal_positional_accuracy: (
        DqAbsoluteExternalPositionalAccuracy
        | DqGriddedDataPositionalAccuracy
        | DqRelativeInternalPositionalAccuracy
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DQ_AbsoluteExternalPositionalAccuracy",
                    "type": DqAbsoluteExternalPositionalAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_GriddedDataPositionalAccuracy",
                    "type": DqGriddedDataPositionalAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_RelativeInternalPositionalAccuracy",
                    "type": DqRelativeInternalPositionalAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
