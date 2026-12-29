from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.code_type import (
    CodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.date_time_type import (
    DateTimeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.idtype import (
    Idtype,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_component_type import (
    BaseComponentType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_reference_component_optional_type_categories import (
    BaseReferenceComponentOptionalTypeCategories,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_reference_component_optional_type_ids import (
    BaseReferenceComponentOptionalTypeIds,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.time_period_type import (
    TimePeriodType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class BaseReferenceComponentOptionalType(BaseComponentType):
    """
    The base type for all components with an identifier and a lifecycle
    state that reference another business object.
    """

    ids: BaseReferenceComponentOptionalTypeIds | None = field(
        default=None,
        metadata={
            "name": "IDs",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The set of Identifiers for the business object or component. "
                "These should be used to uniquely identifier instances of the "
                "business object or component."
            ),
        },
    )
    name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "NameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The name of the instance of a business object or component."
            ),
        },
    )
    desc_text: TextType | None = field(
        default=None,
        metadata={
            "name": "DescText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "A free text description of a business object or component."
            ),
        },
    )
    full_name: TextType | None = field(
        default=None,
        metadata={
            "name": "FullName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "Full Name of the characteristic.",
        },
    )
    type_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "TypeCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "A classification of the business object or component. This "
                "identifies the sub-type of the instance of object or "
                "component."
            ),
        },
    )
    categories: BaseReferenceComponentOptionalTypeCategories | None = field(
        default=None,
        metadata={
            "name": "Categories",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The set of classifications for the business object or "
                "component."
            ),
        },
    )
    status_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "StatusCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The lifecycle state of the business object or component. This"
                " field is used to track the specific state an instance of an "
                "object or component is in, e.g. the Customer Bill is Active "
                "or the Customer Request has been Cancelled."
            ),
        },
    )
    version_id: Idtype | None = field(
        default=None,
        metadata={
            "name": "VersionID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "A field that identifies the specific version of an instance "
                "of a business object or component. This field should be used "
                "in support of multi-agent environments to control the "
                "concurrency (locking) of the instance."
            ),
        },
    )
    created_date_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "CreatedDateTime",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The date and time the business object or component was "
                "created. A date and time formatted in compliance with the "
                "ISO8601 standard must be used."
            ),
        },
    )
    created_by_id: Idtype | None = field(
        default=None,
        metadata={
            "name": "CreatedByID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The unique ID of the User that created the instance of the "
                "business object or component. This should be used as a "
                "reference to the IDM system and the details about that User."
            ),
        },
    )
    last_modified_date_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "LastModifiedDateTime",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The date and time the business object or component was last "
                "modified. A date and time formatted in compliance with the "
                "ISO8601 standard must be used."
            ),
        },
    )
    last_modified_by_id: Idtype | None = field(
        default=None,
        metadata={
            "name": "LastModifiedByID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The unique ID of the User that last modified the instance of "
                "the business object or component. This should be used as a "
                "reference to the IDM system and the details about that User."
            ),
        },
    )
    validity_period: TimePeriodType | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "A component that states the date and time from which this "
                "business object is effective (or valid) and the date and time"
                " to which it is effective. Again the ISO8601 standard must be"
                " used."
            ),
        },
    )
    relationship_type_code: str | None = field(
        default=None,
        metadata={
            "name": "relationshipTypeCode",
            "type": "Attribute",
            "doc": (
                "An attribute holding the relationship of the parent context "
                "with the referenced business object or component."
            ),
        },
    )
    business_object_type_code: str | None = field(
        default=None,
        metadata={
            "name": "businessObjectTypeCode",
            "type": "Attribute",
            "doc": (
                "The type of the business object being referenced, i.e. "
                "Advanced Shipment Notification or Sales Order."
            ),
        },
    )
