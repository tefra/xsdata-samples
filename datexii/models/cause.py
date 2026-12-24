from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.cause_type_enum_2 import CauseTypeEnum2
from datexii.models.detailed_cause_type import DetailedCauseType
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.situation_record_reference import SituationRecordReference

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Cause:
    cause_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "causeDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    cause_type: CauseTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "causeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    detailed_cause_type: DetailedCauseType | None = field(
        default=None,
        metadata={
            "name": "detailedCauseType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    managed_cause: SituationRecordReference | None = field(
        default=None,
        metadata={
            "name": "managedCause",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    cause_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_causeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
