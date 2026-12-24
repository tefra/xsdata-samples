from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.permit_owner_type_enum_2 import PermitOwnerTypeEnum2
from datexii.models.permit_subject_to_fee import PermitSubjectToFee
from datexii.models.permit_type_enum_2 import PermitTypeEnum2
from datexii.models.point_location import PointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PermitInformation:
    application_required: bool | None = field(
        default=None,
        metadata={
            "name": "applicationRequired",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    location_related_permit: bool | None = field(
        default=None,
        metadata={
            "name": "locationRelatedPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    max_duration_of_permit: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "maxDurationOfPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    where_to_apply_for_permit: str | None = field(
        default=None,
        metadata={
            "name": "whereToApplyForPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    where_to_call_for_permit: str | None = field(
        default=None,
        metadata={
            "name": "whereToCallForPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 1024,
        },
    )
    permit_owner_type: PermitOwnerTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "permitOwnerType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    url_for_further_information: str | None = field(
        default=None,
        metadata={
            "name": "urlForFurtherInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    how_to_obtain_permit: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "howToObtainPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_type: PermitTypeEnum2 = field(
        metadata={
            "name": "permitType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    disabled_parking_permit: bool | None = field(
        default=None,
        metadata={
            "name": "disabledParkingPermit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    minimum_time_to_next_entry: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "minimumTimeToNextEntry",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_subject_to_fee: PermitSubjectToFee | None = field(
        default=None,
        metadata={
            "name": "permitSubjectToFee",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    location_of_registration_machine: list[PointLocation] = field(
        default_factory=list,
        metadata={
            "name": "locationOfRegistrationMachine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_permitInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
