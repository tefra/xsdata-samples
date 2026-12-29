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
    """
    :ivar name: The name of the individual.
    :ivar birth_date: Date on which the Individual was born.
    :ivar death_date: Date on which the Individual died.
    :ivar death_indicator: Flag indicating whether the Individual has
        died
    :ivar nationality_code: Nationality of the Individual
    :ivar language_code: Language of the Individual
    :ivar gender_code: Gender of the Individual
    :ivar marital_status_code: Martial status of the Individual
    :ivar employee_code:
    """

    name: IndividualActorNameType | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    birth_date: DateType | None = field(
        default=None,
        metadata={
            "name": "BirthDate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    death_date: DateType | None = field(
        default=None,
        metadata={
            "name": "DeathDate",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    death_indicator: IndicatorType | None = field(
        default=None,
        metadata={
            "name": "DeathIndicator",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    nationality_code: CodeType | None = field(
        default=None,
        metadata={
            "name": "NationalityCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    language_code: str | None = field(
        default=None,
        metadata={
            "name": "LanguageCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    gender_code: GenderCodeType | None = field(
        default=None,
        metadata={
            "name": "GenderCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    marital_status_code: MaritalStatusCodeType | None = field(
        default=None,
        metadata={
            "name": "MaritalStatusCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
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
