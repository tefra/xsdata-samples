from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from datexii.models.eligibility_2 import Eligibility2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.rate_availability_type_enum_4 import (
    RateAvailabilityTypeEnum4,
)
from datexii.models.rate_line_collection_2 import RateLineCollection2
from datexii.models.rate_table_versioned_reference_2 import (
    RateTableVersionedReference2,
)
from datexii.models.rate_type_enum_4 import RateTypeEnum4
from datexii.models.rates_2 import Rates2
from datexii.models.referenceable_organisation_versioned_reference import (
    ReferenceableOrganisationVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateTable2(Rates2):
    class Meta:
        name = "RateTable"

    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_table_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "rateTableName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    active_times: list[XmlDuration] = field(
        default_factory=list,
        metadata={
            "name": "activeTimes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    availability: RateAvailabilityTypeEnum4 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_responsible_party: (
        ReferenceableOrganisationVersionedReference | None
    ) = field(
        default=None,
        metadata={
            "name": "rateResponsibleParty",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_supersede_link: RateTableVersionedReference2 | None = field(
        default=None,
        metadata={
            "name": "rateSupersedeLink",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    validation: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_type: RateTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "rateType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    validity_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "validityStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    validity_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "validityEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    additional_information: str | None = field(
        default=None,
        metadata={
            "name": "additionalInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_line_collection: list[RateLineCollection2] = field(
        default_factory=list,
        metadata={
            "name": "rateLineCollection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    eligibility: Eligibility2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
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
