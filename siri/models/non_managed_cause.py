from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.cause import Cause
from siri.models.cause_type_enum import CauseTypeEnum
from siri.models.extension_type import ExtensionType
from siri.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class NonManagedCause(Cause):
    cause_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "causeDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    cause_type: CauseTypeEnum | None = field(
        default=None,
        metadata={
            "name": "causeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    non_managed_cause_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "nonManagedCauseExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
