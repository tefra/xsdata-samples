from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aerial_refuelling_anchor_property_type import (
    AerialRefuellingAnchorPropertyType,
)
from aixm.models.aerial_refuelling_property_type import (
    AerialRefuellingPropertyType,
)
from aixm.models.aerial_refuelling_track_property_type import (
    AerialRefuellingTrackPropertyType,
)
from aixm.models.airspace_property_type import AirspacePropertyType
from aixm.models.authority_for_aerial_refuelling_property_type import (
    AuthorityForAerialRefuellingPropertyType,
)
from aixm.models.code_aerial_refuelling_prefix_type import (
    CodeAerialRefuellingPrefixType,
)
from aixm.models.code_aerial_refuelling_type import CodeAerialRefuellingType
from aixm.models.code_cardinal_direction_type import CodeCardinalDirectionType
from aixm.models.code_direction_turn_type import CodeDirectionTurnType
from aixm.models.code_tacanchannel_type import CodeTacanchannelType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.no_number_type import NoNumberType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.route_availability_property_type import (
    RouteAvailabilityPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.text_name_type import TextNameType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingTimeSliceType(AbstractAixmtimeSliceType):
    designator_prefix: CodeAerialRefuellingPrefixType | None = field(
        default=None,
        metadata={
            "name": "designatorPrefix",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_number: NoNumberType | None = field(
        default=None,
        metadata={
            "name": "designatorNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_suffix: TextDesignatorType | None = field(
        default=None,
        metadata={
            "name": "designatorSuffix",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_direction: CodeCardinalDirectionType | None = field(
        default=None,
        metadata={
            "name": "designatorDirection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeAerialRefuellingType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radar_beacon_setting: NoNumberType | None = field(
        default=None,
        metadata={
            "name": "radarBeaconSetting",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    xband_radar_setting: NoNumberType | None = field(
        default=None,
        metadata={
            "name": "xbandRadarSetting",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    tanker_channel: CodeTacanchannelType | None = field(
        default=None,
        metadata={
            "name": "tankerChannel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    receiver_channel: CodeTacanchannelType | None = field(
        default=None,
        metadata={
            "name": "receiverChannel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    helicopter_route: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "helicopterRoute",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    special_refuelling: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "specialRefuelling",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    bidirectional_use: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "bidirectionalUse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reverse_direction_turn: CodeDirectionTurnType | None = field(
        default=None,
        metadata={
            "name": "reverseDirectionTurn",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[RouteAvailabilityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    protecting_airspace: list[AirspacePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "protectingAirspace",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    track: list[AerialRefuellingTrackPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    anchor: list[AerialRefuellingAnchorPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    opposite_track: AerialRefuellingPropertyType | None = field(
        default=None,
        metadata={
            "name": "oppositeTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    managing_organisation: list[
        AuthorityForAerialRefuellingPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "managingOrganisation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[AerialRefuellingTimeSliceType.Extension] = field(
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
