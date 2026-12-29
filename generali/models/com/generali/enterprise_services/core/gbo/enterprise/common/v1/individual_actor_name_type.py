from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.code_type import (
    CodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_component_type import (
    BaseComponentType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class IndividualActorNameType(BaseComponentType):
    title_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "TitleCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Is the title of the person. e.g. Mr., Dr. Ms.",
        },
    )
    first_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FirstNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The primary chosen name. Also known as given name.",
        },
    )
    middle_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "MiddleNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The person middle name",
        },
    )
    middle_initial_text: TextType | None = field(
        default=None,
        metadata={
            "name": "MiddleInitialText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The person middle initial name",
        },
    )
    family_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FamilyNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The person family name",
        },
    )
    prefix_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "PrefixCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "Prefix to the last name that is not considered part of the "
                "last name, such as German von or French dela, etc."
            ),
        },
    )
    suffix_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "SuffixCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "Suffix to the last name, such as Senior, III, the Third etc."
            ),
        },
    )
    salutation_text: TextType | None = field(
        default=None,
        metadata={
            "name": "SalutationText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Way the person is addressed e.g. Honorable etc",
        },
    )
    formatted_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FormattedNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Formatted name",
        },
    )
    aristocratic_title_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "AristocraticTitleCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Aristocratic Title e.g. Duke, Knight",
        },
    )
    legal_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "LegalNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Legal Name by which the person is addressed",
        },
    )
    preferred_given_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "PreferredGivenNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Name by which the person prefers to be addressed",
        },
    )
