from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.address_type import (
    AddressType,
)
from generali.models.com.generali.enterprise_services.core.gbo.enterprise.organisation.v1.extended_record_type import (
    ExtendedRecordType,
)
from generali.models.com.generali.enterprise_services.core.gbo.enterprise.organisation.v1.organisation_gbotype_party_roles import (
    OrganisationGbotypePartyRoles,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1"


@dataclass(kw_only=True)
class OrganisationGbotype:
    """
    - <xs:description
      xmlns:xs="http://www.w3.org/2001/XMLSchema">Documentation for the
      elements below can be found at
      https://itservices.generali.co.uk/workspace/display/BPR/Organization+Data+Dictionary
      </xs:description>
    """

    class Meta:
        name = "OrganisationGBOType"

    dunsnumber: str | None = field(
        default=None,
        metadata={
            "name": "DUNSNumber",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "length": 9,
            "pattern": r"^(?:([0-9]{9}))$",
        },
    )
    gunsnumber: str | None = field(
        default=None,
        metadata={
            "name": "GUNSNumber",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "length": 10,
            "pattern": r"^(?:G([0-9]{9}))$",
        },
    )
    full_name: str | None = field(
        default=None,
        metadata={
            "name": "FullName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "doc": "The legal name of the Organisation",
        },
    )
    primary_address: AddressType = field(
        metadata={
            "name": "PrimaryAddress",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        }
    )
    gen_global_ultimate_guns: str | None = field(
        default=None,
        metadata={
            "name": "GenGlobalUltimateGUNS",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "length": 10,
            "pattern": r"^(?:G([0-9]{9}))$",
        },
    )
    ultimate_gunsname: str | None = field(
        default=None,
        metadata={
            "name": "UltimateGUNSName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    ultimate_dunsnumber: str | None = field(
        default=None,
        metadata={
            "name": "UltimateDUNSNumber",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "length": 9,
            "pattern": r"^(?:([0-9]{9}))$",
        },
    )
    national_id: str | None = field(
        default=None,
        metadata={
            "name": "NationalID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    national_idtype: str | None = field(
        default=None,
        metadata={
            "name": "NationalIDType",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    sic: str | None = field(
        default=None,
        metadata={
            "name": "SIC",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    out_of_business: bool | None = field(
        default=None,
        metadata={
            "name": "OutOfBusiness",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    party_roles: OrganisationGbotypePartyRoles | None = field(
        default=None,
        metadata={
            "name": "PartyRoles",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    duplicate: bool | None = field(
        default=None,
        metadata={
            "name": "Duplicate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    is_linked: bool | None = field(
        default=None,
        metadata={
            "name": "IsLinked",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    active: bool | None = field(
        default=None,
        metadata={
            "name": "Active",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    creation_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "CreationDate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "doc": (
                "The date and time the business object or component was "
                "created. A date and time formatted in compliance with the "
                "ISO8601 standard must be used."
            ),
        },
    )
    date_last_update: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "DateLastUpdate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
            "doc": (
                "The date and time the business object or component was last "
                "modified. A date and time formatted in compliance with the "
                "ISO8601 standard must be used."
            ),
        },
    )
    user_last_change_by: str | None = field(
        default=None,
        metadata={
            "name": "UserLastChangeBy",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
    extended_record: ExtendedRecordType | None = field(
        default=None,
        metadata={
            "name": "ExtendedRecord",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/organisation/v1",
        },
    )
