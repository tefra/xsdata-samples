from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .contact_structure import ContactStructure
from .entity_in_version_structure import (
    DataManagedObjectStructure,
    ValidBetweenVersionStructure,
)
from .external_object_ref_structure import ExternalObjectRefStructure
from .locale import Locale
from .multilingual_string import MultilingualString
from .organisation_parts_rel_structure import OrganisationPartsRelStructure
from .organisation_refs_rel_structure import OrganisationRefsRelStructure
from .organisation_type_enumeration import OrganisationTypeEnumeration
from .private_code import PrivateCode
from .public_code_structure import PublicCodeStructure
from .related_organisations_rel_structure import (
    RelatedOrganisationsRelStructure,
)
from .responsibility_sets_rel_structure import ResponsibilitySetsRelStructure
from .type_of_organisation_refs_rel_structure import (
    TypeOfOrganisationRefsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OrganisationVersionStructure(DataManagedObjectStructure):
    """
    Type for an ORGANISATION.

    Attributes:
        public_code: Public code to use for ORGANISATION.
        private_code: DEPRECATED - use privateCodes. -v2.0
        company_number: Company registration number including Country
            prefix.
        vatnumber: Company registered tax number including Country
            prefix. +v2.0
        external_operator_ref: An alternative code that uniquely
            identifies the OPERATOR. Specifically for use in AVMS
            systems. For VDV compatibility. DEPRECATED - use
            privateCodes. -v2.0
        name: The name of the ORGANISATION.
        short_name: A short name of the ORGANISATION.
        legal_name: The legal name of the ORGANISATION, if different
            from Name.
        trading_name: The Trading name of the ORGANISATION given to the
            Public - If different from Name or Legal Name.
        alternative_names: Alternativie names for ORGANISATION.
        description: Description of ORGANISATION.
        remarks: Further remarks about ORGANISATION.
        locale:
        contact_details: Contact details for ORGANISATION for Public
            use.
        private_contact_details: Contact details for ORGANISATION
            Private use.
        organisation_type: Type of ORGANISATION.
        types_of_organisation: Classification of OPERATOR. Used for
            arbitrary documentation.
        status: Whether the ORGANISATION is active. Default is true.
        validity_period: Period when the ORGANISATION is valid.[NOTE
            COULD DROP THIS NOW that have VALIDITY PERIOD on base.
        parts: Parts of the ORGANISATION.
        own_responsibility_sets: Own RESPONSIBILITY SETs V1.1
        delegated_responsibility_sets: Delegated responsibility SETS.
        delegated_from: Other ORGANISATIONs that delegate to this
            ORGANISATION. (TAP TSI B1.)
        related_organisations: Related ORGANISATIONs +v1.2,2
    """

    class Meta:
        name = "Organisation_VersionStructure"

    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    company_number: str | None = field(
        default=None,
        metadata={
            "name": "CompanyNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vatnumber: str | None = field(
        default=None,
        metadata={
            "name": "VATNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    external_operator_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalOperatorRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    legal_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "LegalName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    trading_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "TradingName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    remarks: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Remarks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locale: Locale | None = field(
        default=None,
        metadata={
            "name": "Locale",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contact_details: ContactStructure | None = field(
        default=None,
        metadata={
            "name": "ContactDetails",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_contact_details: ContactStructure | None = field(
        default=None,
        metadata={
            "name": "PrivateContactDetails",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    organisation_type: Sequence[OrganisationTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "OrganisationType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    types_of_organisation: TypeOfOrganisationRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfOrganisation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    status: bool | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    validity_period: OrganisationVersionStructure.ValidityPeriod | None = (
        field(
            default=None,
            metadata={
                "name": "ValidityPeriod",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    parts: OrganisationPartsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    own_responsibility_sets: ResponsibilitySetsRelStructure | None = field(
        default=None,
        metadata={
            "name": "ownResponsibilitySets",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    delegated_responsibility_sets: ResponsibilitySetsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "delegatedResponsibilitySets",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    delegated_from: OrganisationRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "delegatedFrom",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    related_organisations: RelatedOrganisationsRelStructure | None = field(
        default=None,
        metadata={
            "name": "relatedOrganisations",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class ValidityPeriod(ValidBetweenVersionStructure):
        """
        Attributes:
            name: Name of VALIDITY CONDITION.
            description: Description of VALIDITY CONDITION.
            conditioned_object_ref: Entity to which condition
                specifically attaches.
            with_condition_ref: CONDITION with which this rule is
                logically ANDed.
            key_list: A list of alternative Key values for an element.
            private_codes: A list of private codes that uniquely
                identify the element. May be used for inter-operating
                with other (legacy) systems. +v2.0
            extensions:
            branding_ref:
            validity_conditions_or_valid_between:
            alternative_texts: Additional Translations of text elements.
        """

        name: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        description: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        conditioned_object_ref: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        with_condition_ref: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        key_list: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        private_codes: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        extensions: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        branding_ref: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        validity_conditions_or_valid_between: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
        alternative_texts: Any = field(
            init=False,
            default=None,
            metadata={
                "type": "Ignore",
            },
        )
