from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.code_type import (
    CodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.date_type import (
    DateType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.indicator_type import (
    IndicatorType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_component_type import (
    BaseComponentType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.gender_code_type import (
    GenderCodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.marital_status_code_type import (
    MaritalStatusCodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.enterprise.common.v1.individual_actor_name_type import (
    IndividualActorNameType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class IndividualActorType(BaseComponentType):
    name: IndividualActorNameType | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The name of the individual.",
        },
    )
    birth_date: DateType | None = field(
        default=None,
        metadata={
            "name": "BirthDate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Date on which the Individual was born.",
        },
    )
    death_date: DateType | None = field(
        default=None,
        metadata={
            "name": "DeathDate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Date on which the Individual died.",
        },
    )
    death_indicator: IndicatorType | None = field(
        default=None,
        metadata={
            "name": "DeathIndicator",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Flag indicating whether the Individual has died",
        },
    )
    nationality_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "NationalityCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Nationality of the Individual",
        },
    )
    language_code: str | None = field(
        default=None,
        metadata={
            "name": "LanguageCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Language of the Individual",
        },
    )
    gender_code: GenderCodeType | None = field(
        default=None,
        metadata={
            "name": "GenderCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Gender of the Individual",
        },
    )
    marital_status_code: MaritalStatusCodeType | None = field(
        default=None,
        metadata={
            "name": "MaritalStatusCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "Martial status of the Individual",
        },
    )
    employee_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "EmployeeCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
