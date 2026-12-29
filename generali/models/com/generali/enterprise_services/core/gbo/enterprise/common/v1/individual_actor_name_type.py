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
    """
    :ivar title_code: Is the title of the person. e.g. Mr., Dr. Ms.
    :ivar first_name_text: The primary chosen name. Also known as given
        name.
    :ivar middle_name_text: The person middle name
    :ivar middle_initial_text: The person middle initial name
    :ivar family_name_text: The person family name
    :ivar prefix_code: Prefix to the last name that is not considered
        part of the last name, such as German von or French dela, etc.
    :ivar suffix_code: Suffix to the last name, such as Senior, III, the
        Third etc.
    :ivar salutation_text: Way the person is addressed e.g. Honorable
        etc
    :ivar formatted_name_text: Formatted name
    :ivar aristocratic_title_code: Aristocratic Title e.g. Duke, Knight
    :ivar legal_name_text: Legal Name by which the person is addressed
    :ivar preferred_given_name_text: Name by which the person prefers to
        be addressed
    """

    title_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "TitleCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    first_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FirstNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    middle_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "MiddleNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    middle_initial_text: TextType | None = field(
        default=None,
        metadata={
            "name": "MiddleInitialText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    family_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FamilyNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    prefix_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "PrefixCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    suffix_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "SuffixCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    salutation_text: TextType | None = field(
        default=None,
        metadata={
            "name": "SalutationText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    formatted_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FormattedNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    aristocratic_title_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "AristocraticTitleCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    legal_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "LegalNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    preferred_given_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "PreferredGivenNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
