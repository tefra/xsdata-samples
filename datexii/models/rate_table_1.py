from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_versioned_reference_1 import (
    OrganisationVersionedReference1,
)
from datexii.models.rate_availability_type_enum_3 import (
    RateAvailabilityTypeEnum3,
)
from datexii.models.rate_eligibility import RateEligibility
from datexii.models.rate_line_collection_1 import RateLineCollection1
from datexii.models.rate_table_versioned_reference_1 import (
    RateTableVersionedReference1,
)
from datexii.models.rate_type_enum_3 import RateTypeEnum3
from datexii.models.rates_1 import Rates1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateTable1(Rates1):
    class Meta:
        name = "RateTable"

    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_table_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "rateTableName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    active_times: list[XmlDuration] = field(
        default_factory=list,
        metadata={
            "name": "activeTimes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    availability: RateAvailabilityTypeEnum3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_responsible_party: OrganisationVersionedReference1 | None = field(
        default=None,
        metadata={
            "name": "rateResponsibleParty",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_supersede_link: RateTableVersionedReference1 | None = field(
        default=None,
        metadata={
            "name": "rateSupersedeLink",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    validation: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_type: RateTypeEnum3 | None = field(
        default=None,
        metadata={
            "name": "rateType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    validity_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "validityStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    validity_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "validityEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    additional_information: str | None = field(
        default=None,
        metadata={
            "name": "additionalInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_line_collection: list[RateLineCollection1] = field(
        default_factory=list,
        metadata={
            "name": "rateLineCollection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_eligibility: RateEligibility | None = field(
        default=None,
        metadata={
            "name": "rateEligibility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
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
