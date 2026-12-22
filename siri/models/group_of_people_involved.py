from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.injury_status_type_enum import InjuryStatusTypeEnum
from siri.models.involvement_roles_enum import InvolvementRolesEnum
from siri.models.person_category_enum import PersonCategoryEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class GroupOfPeopleInvolved:
    number_of_people: int | None = field(
        default=None,
        metadata={
            "name": "numberOfPeople",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    injury_status: InjuryStatusTypeEnum | None = field(
        default=None,
        metadata={
            "name": "injuryStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    involvement_role: InvolvementRolesEnum | None = field(
        default=None,
        metadata={
            "name": "involvementRole",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    category_of_people_involved: PersonCategoryEnum | None = field(
        default=None,
        metadata={
            "name": "categoryOfPeopleInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    group_of_people_involved_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "groupOfPeopleInvolvedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
