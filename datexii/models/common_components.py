from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.additional_characteristics import AdditionalCharacteristics
from datexii.models.characteristics import Characteristics
from datexii.models.extension_type import ExtensionType
from datexii.models.marketing import Marketing
from datexii.models.operating_pattern import OperatingPattern
from datexii.models.parking_route import ParkingRoute
from datexii.models.parking_vms import ParkingVms
from datexii.models.permits_and_prohibitions import PermitsAndProhibitions
from datexii.models.rgb_colour import RgbColour
from datexii.models.safety_standard_classification import (
    SafetyStandardClassification,
)
from datexii.models.threshold_configuration import ThresholdConfiguration

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class CommonComponents:
    rgb_colour: list[RgbColour] = field(
        default_factory=list,
        metadata={
            "name": "rgbColour",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    characteristics: list[Characteristics] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_route: list[ParkingRoute] = field(
        default_factory=list,
        metadata={
            "name": "parkingRoute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    marketing: Marketing | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    safety_standard_classification: list[SafetyStandardClassification] = field(
        default_factory=list,
        metadata={
            "name": "safetyStandardClassification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_vms: list[ParkingVms] = field(
        default_factory=list,
        metadata={
            "name": "parkingVms",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    permits_and_prohibitions: list[PermitsAndProhibitions] = field(
        default_factory=list,
        metadata={
            "name": "permitsAndProhibitions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    additional_characteristics: AdditionalCharacteristics | None = field(
        default=None,
        metadata={
            "name": "additionalCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern: list[OperatingPattern] = field(
        default_factory=list,
        metadata={
            "name": "operatingPattern",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    threshold_configuration: ThresholdConfiguration | None = field(
        default=None,
        metadata={
            "name": "thresholdConfiguration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    common_components_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_commonComponentsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
