from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.datex_pictogram_enum import DatexPictogramEnum
from siri.models.extension_type import ExtensionType
from siri.models.multilingual_string import MultilingualString
from siri.models.operator_action import OperatorAction

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class SignSetting(OperatorAction):
    datex_pictogram: list[DatexPictogramEnum] = field(
        default_factory=list,
        metadata={
            "name": "datexPictogram",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
        },
    )
    pictogram_list: str | None = field(
        default=None,
        metadata={
            "name": "pictogramList",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_length": 1024,
        },
    )
    pictogram_list_entry: list[str] = field(
        default_factory=list,
        metadata={
            "name": "pictogramListEntry",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_occurs": 2,
            "max_length": 1024,
        },
    )
    reason_for_setting: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "reasonForSetting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    set_by: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "setBy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    sign_address: str | None = field(
        default=None,
        metadata={
            "name": "signAddress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_length": 1024,
        },
    )
    time_last_set: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "timeLastSet",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    sign_setting_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "signSettingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
