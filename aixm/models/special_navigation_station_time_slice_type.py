from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.authority_for_special_navigation_station_property_type import (
    AuthorityForSpecialNavigationStationPropertyType,
)
from aixm.models.code_radio_emission_type import CodeRadioEmissionType
from aixm.models.code_special_navigation_station_type import (
    CodeSpecialNavigationStationType,
)
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.special_navigation_station_status_property_type import (
    SpecialNavigationStationStatusPropertyType,
)
from aixm.models.special_navigation_system_property_type import (
    SpecialNavigationSystemPropertyType,
)
from aixm.models.text_name_type import TextNameType
from aixm.models.val_frequency_type import ValFrequencyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationStationTimeSliceType(AbstractAixmtimeSliceType):
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeSpecialNavigationStationType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    frequency: ValFrequencyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    emission: CodeRadioEmissionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    system_chain: SpecialNavigationSystemPropertyType | None = field(
        default=None,
        metadata={
            "name": "systemChain",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    responsible_organisation: (
        AuthorityForSpecialNavigationStationPropertyType | None
    ) = field(
        default=None,
        metadata={
            "name": "responsibleOrganisation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    position: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[SpecialNavigationStationStatusPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[SpecialNavigationStationTimeSliceType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
