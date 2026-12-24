from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.image_3 import Image3
from datexii.models.message_information_type_enum_2 import (
    MessageInformationTypeEnum2,
)
from datexii.models.multilingual_string import MultilingualString
from datexii.models.setting_reason_enum_2 import SettingReasonEnum2
from datexii.models.situation_record_versioned_reference_2 import (
    SituationRecordVersionedReference2,
)
from datexii.models.situation_versioned_reference_2 import (
    SituationVersionedReference2,
)
from datexii.models.vms_message_display_area_index_display_area_settings import (
    VmsMessageDisplayAreaIndexDisplayAreaSettings,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsMessage:
    associated_traffic_management_plan: str | None = field(
        default=None,
        metadata={
            "name": "associatedTrafficManagementPlan",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    message_set_by: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "messageSetBy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    set_by_system: bool | None = field(
        default=None,
        metadata={
            "name": "setBySystem",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    reason_for_setting: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "reasonForSetting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    coded_reason_for_setting: SettingReasonEnum2 | None = field(
        default=None,
        metadata={
            "name": "codedReasonForSetting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    message_information_type: list[MessageInformationTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "messageInformationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    primary_setting: bool | None = field(
        default=None,
        metadata={
            "name": "primarySetting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    mare_nostrum_compliant: bool | None = field(
        default=None,
        metadata={
            "name": "mareNostrumCompliant",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    time_last_set: XmlDateTime = field(
        metadata={
            "name": "timeLastSet",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    requested_by: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "requestedBy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    related_situation: list[SituationVersionedReference2] = field(
        default_factory=list,
        metadata={
            "name": "relatedSituation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    related_situation_record: list[SituationRecordVersionedReference2] = field(
        default_factory=list,
        metadata={
            "name": "relatedSituationRecord",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    distance_from_closest_situation_record: float | None = field(
        default=None,
        metadata={
            "name": "distanceFromClosestSituationRecord",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    sequencing_interval: float | None = field(
        default=None,
        metadata={
            "name": "sequencingInterval",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_area_settings: list[
        VmsMessageDisplayAreaIndexDisplayAreaSettings
    ] = field(
        default_factory=list,
        metadata={
            "name": "displayAreaSettings",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    image: Image3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_message_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsMessageExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
