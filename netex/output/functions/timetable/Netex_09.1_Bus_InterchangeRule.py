from decimal import Decimal
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.authority_ref import AuthorityRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection import Connection
from netex.models.connection_end_structure import ConnectionEndStructure
from netex.models.connection_ref_structure import ConnectionRefStructure
from netex.models.control_centre import ControlCentre
from netex.models.control_centre_ref import ControlCentreRef
from netex.models.control_centres_in_frame_rel_structure import ControlCentresInFrameRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.direction import Direction
from netex.models.direction_ref import DirectionRef
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.interchange_rule import InterchangeRule
from netex.models.interchange_rule_parameter_structure import InterchangeRuleParameterStructure
from netex.models.interchange_rules_in_frame_rel_structure import InterchangeRulesInFrameRelStructure
from netex.models.line import Line
from netex.models.line_in_direction_ref import LineInDirectionRef
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetable_frame_ref import TimetableFrameRef
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.transfers_in_frame_rel_structure import TransfersInFrameRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='hde:CAL_02',
                                version='any',
                                from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        TimetableFrameRef(
                            value='REQUEST',
                            ref='hde:TimetableFrameTIM_23_O'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Example  of simple intyerchange rulkes',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='hde:CAL_02',
                version='2',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mybus',
                            xmlns='mybus',
                            xmlns_url='http://www.mybuses.eu/stuff',
                            description=MultilingualString(
                                content=[
                                    'My buses',
                                ]
                            )
                        ),
                        Codespace(
                            id='hde',
                            xmlns='hde',
                            xmlns_url='http://www.halt.de/',
                            description=MultilingualString(
                                content=[
                                    'Stop data  data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mybus'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:svf_12',
                            version='1',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for route 24 ',
                                ]
                            ),
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='mybus:DR_hbf',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Station',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'HBFd',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Lake',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Lake',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Forest',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Forest',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_MarketHall',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Market Hall',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Museum',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Museum',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Tower',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tower',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_TownHall',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Town Hall',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Outskirts',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Outskirts',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Opera',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Opera',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_IndustrieparkWest',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Industriepark West',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_CarPArk',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Car Park',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Stadium',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stadium',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Hospital',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Hospital',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:LN_1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 1  Lake to Forest',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 1',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='1'
                                        )
                                    ),
                                    Line(
                                        id='mybus:LN_2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 2  Market hall to Museum',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 2',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='2'
                                        )
                                    ),
                                    Line(
                                        id='mybus:LN_3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 3 Tower to Town Hall',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 3',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='3'
                                        )
                                    ),
                                    Line(
                                        id='mybus:LN_4',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 4  Outskirts to Opera',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 5',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='5'
                                        )
                                    ),
                                    Line(
                                        id='mybus:LN_5',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 5 IndustriePark West  to Carparkl',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 5',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='5'
                                        )
                                    ),
                                    Line(
                                        id='mybus:LN_6',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 6 Stadium to Hospitall',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 6',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='6'
                                        )
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='mybus:SSP_025',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Station',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.0000'),
                                            latitude=Decimal('0.1000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Main Station',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.RAIL,
                                            AllPublicTransportModesEnumeration.BUS,
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.2000'),
                                            latitude=Decimal('0.2000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_003',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley Crescent',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Charley',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_011',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Park Lane',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.34000'),
                                            latitude=Decimal('0.34000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Park Lane',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_012',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Hospital',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.34000'),
                                            latitude=Decimal('0.34000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Hospital   ',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                ]
                            ),
                            connections=TransfersInFrameRelStructure(
                                transfer=[
                                    Connection(
                                        id='mybus:CX_25',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Connect at Main station',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT5M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_025'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_025'
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='hde:TIM_23_O',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='hde:Cnd001',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'Sept  to March',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 3, 31, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='2',
                            name=MultilingualString(
                                content=[
                                    'Winter timetable for route 23 outbound',
                                ]
                            ),
                            interchange_rules=InterchangeRulesInFrameRelStructure(
                                interchange_rule=[
                                    InterchangeRule(
                                        id='hde:IR_25_all_f',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Station - All  inbound',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:CX_25'
                                        ),
                                        priority=5,
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=True,
                                        maximum_wait_time=XmlDuration("PT2M"),
                                        maximum_automatic_wait_time=XmlDuration("PT2M"),
                                        standard_transfer_time=XmlDuration("PT5M"),
                                        minimum_transfer_time=XmlDuration("PT3M"),
                                        maximum_transfer_time=XmlDuration("PT8M"),
                                        control_centre_ref=ControlCentreRef(
                                            value='',
                                            version='101',
                                            ref='hde:123'
                                        ),
                                        feeder_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                EmptyType2.VALUE,
                                            ],
                                            maximum_interchange_window=XmlDuration("PT5M")
                                        )
                                    ),
                                    InterchangeRule(
                                        id='hde:IR_25_LN1_f',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Station - Line 1 inbound Special rule',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:CX_25'
                                        ),
                                        priority=1,
                                        planned=True,
                                        guaranteed=True,
                                        advertised=True,
                                        controlled=True,
                                        standard_wait_time=XmlDuration("PT3M"),
                                        maximum_wait_time=XmlDuration("PT3M"),
                                        maximum_automatic_wait_time=XmlDuration("PT1M"),
                                        control_centre_ref=ControlCentreRef(
                                            value='',
                                            version='101',
                                            ref='hde:123'
                                        ),
                                        feeder_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LineInDirectionRef(
                                                    line_ref=LineRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:LN_1'
                                                    ),
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:DR_hbf'
                                                    )
                                                ),
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_025'
                                            ),
                                            adjacent_stop_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_003'
                                            ),
                                            end_stop_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_002'
                                            ),
                                            maximum_interchange_window=XmlDuration("PT4M")
                                        )
                                    ),
                                    InterchangeRule(
                                        id='hde:IR_25_all_d',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Station - All lines outboundv ',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:CX_25'
                                        ),
                                        priority=5,
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=True,
                                        standard_wait_time=XmlDuration("PT2M"),
                                        maximum_wait_time=XmlDuration("PT2M"),
                                        maximum_automatic_wait_time=XmlDuration("PT2M"),
                                        standard_transfer_time=XmlDuration("PT5M"),
                                        minimum_transfer_time=XmlDuration("PT3M"),
                                        maximum_transfer_time=XmlDuration("PT8M"),
                                        control_centre_ref=ControlCentreRef(
                                            value='',
                                            version='101',
                                            ref='hde:123'
                                        ),
                                        distributor_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                EmptyType2.VALUE,
                                            ],
                                            maximum_interchange_window=XmlDuration("PT5M")
                                        )
                                    ),
                                    InterchangeRule(
                                        id='hde:IR_25_LN6_d',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Station - Line 6 outbound ',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:CX_25'
                                        ),
                                        priority=5,
                                        planned=True,
                                        guaranteed=True,
                                        advertised=True,
                                        controlled=True,
                                        standard_wait_time=XmlDuration("PT4M"),
                                        maximum_wait_time=XmlDuration("PT4M"),
                                        maximum_automatic_wait_time=XmlDuration("PT4M"),
                                        standard_transfer_time=XmlDuration("PT5M"),
                                        minimum_transfer_time=XmlDuration("PT3M"),
                                        maximum_transfer_time=XmlDuration("PT8M"),
                                        control_centre_ref=ControlCentreRef(
                                            value='',
                                            version='101',
                                            ref='hde:123'
                                        ),
                                        distributor_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LineInDirectionRef(
                                                    line_ref=LineRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:LN_6'
                                                    ),
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:DR_Hospital'
                                                    )
                                                ),
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_025'
                                            ),
                                            adjacent_stop_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_011'
                                            ),
                                            end_stop_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='mybus:SSP_012'
                                            ),
                                            maximum_interchange_window=XmlDuration("PT5M")
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='hde:RS_23_O',
                            version='2',
                            name=MultilingualString(
                                content=[
                                    'Resoucres',
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='hde:TFO',
                                        version='101',
                                        name=MultilingualString(
                                            content=[
                                                'Mission Central',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            control_centres=ControlCentresInFrameRelStructure(
                                control_centre=[
                                    ControlCentre(
                                        id='hde:123',
                                        version='101',
                                        name=MultilingualString(
                                            content=[
                                                'Mission Central',
                                            ]
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=AuthorityRef(
                                            value='',
                                            version='101',
                                            ref='hde:TFO'
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
