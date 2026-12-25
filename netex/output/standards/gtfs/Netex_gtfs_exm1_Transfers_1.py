from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection import Connection
from netex.models.connection_end_structure import ConnectionEndStructure
from netex.models.connection_ref_structure import ConnectionRefStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.interchange_rule import InterchangeRule
from netex.models.interchange_rules_in_frame_rel_structure import InterchangeRulesInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.service_frame import ServiceFrame
from netex.models.timetable_frame import TimetableFrame
from netex.models.transfer_constraint_type_enumeration import TransferConstraintTypeEnumeration
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.transfer_restriction import TransferRestriction
from netex.models.transfer_restrictions_in_frame_rel_structure import TransferRestrictionsInFrameRelStructure
from netex.models.transfers_in_frame_rel_structure import TransfersInFrameRelStructure
from netex.models.type_of_transfer import TypeOfTransfer
from netex.models.type_of_transfer_ref import TypeOfTransferRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example of GTFS Service Journey data  (trips.txt file)',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='gtfs:GTFS_metadata',
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mygtfsxm',
                            xmlns='mygtfsxm',
                            xmlns_url='http://www.demoagency.com/',
                            description=MultilingualString(
                                content=[
                                    'Demo Agency',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mygtfsxm'
                    ),
                    default_currency='USD'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mygtfsexm:DTA',
                            version='any',
                            connections=TransfersInFrameRelStructure(
                                transfer=[
                                    Connection(
                                        id='mygtfsexm:NADAV+BOONDOCK',
                                        version='any',
                                        type_of_transfer_ref=TypeOfTransferRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:0'
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT6M")
                                        ),
                                        from_value=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:NADAV'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:BOONDOCK'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='mygtfsexm:STAGECOACH+HOLDUP',
                                        version='any',
                                        type_of_transfer_ref=TypeOfTransferRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:1'
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT3M")
                                        ),
                                        from_value=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:STAGECOACH'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:HOLDUP'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='mygtfsexm:DADAN+DARAH',
                                        version='any',
                                        type_of_transfer_ref=TypeOfTransferRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:2'
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT3M")
                                        ),
                                        from_value=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:DADAN'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:DARAH'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='mygtfsexm:BULLFROG+POND',
                                        version='any',
                                        type_of_transfer_ref=TypeOfTransferRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:3'
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT3M")
                                        ),
                                        from_value=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:BULLFROG'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='mygtfsexm:POND'
                                            )
                                        )
                                    ),
                                ]
                            ),
                            transfer_restrictions=TransferRestrictionsInFrameRelStructure(
                                transfer_restriction=[
                                    TransferRestriction(
                                        id='mygtfsexm:NADAV+BOONDOCK',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'No Transfer',
                                            ]
                                        ),
                                        order=1,
                                        type_of_transfer_ref=TypeOfTransferRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:0'
                                        ),
                                        restriction_type=TransferConstraintTypeEnumeration.CANNOT_TRANSFER,
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            ref='mygtfsexm:NADAV'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            ref='mygtfsexm:BOONDOCK'
                                        )
                                    ),
                                    TransferRestriction(
                                        id='mygtfsexm:BULLFROG+POND',
                                        version='any',
                                        order=1,
                                        type_of_transfer_ref=TypeOfTransferRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:3'
                                        ),
                                        both_ways=True,
                                        restriction_type=TransferConstraintTypeEnumeration.CANNOT_TRANSFER,
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            ref='mygtfsexm:BULLFROG'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            ref='mygtfsexm:POND'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='mygtfsexm:TimetableFrame:DTA',
                            version='any',
                            interchange_rules=InterchangeRulesInFrameRelStructure(
                                interchange_rule=[
                                    InterchangeRule(
                                        id='mygtfsexm:NADAV+BOONDOCK',
                                        version='any',
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            ref='mygtfsexm:NADAV+BOONDOCK'
                                        ),
                                        priority=1,
                                        advertised=True
                                    ),
                                    InterchangeRule(
                                        id='mygtfsexm:DADAN+DARAH',
                                        version='any',
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            ref='DADAN+DARAH'
                                        ),
                                        priority=2,
                                        guaranteed=True
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='gtfs:GTFS_BuiltIn_Codes',
                            version='gtfs:1.5',
                            name=MultilingualString(
                                content=[
                                    'GTFS Built in values: Metadata defining Google values:  Stop@Location_type,',
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='gtfs:GTFS_TransferTypes',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Transfer Types transfer@transfer_type',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTransfer(
                                                    id='gtfs:0',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            '0\tRecommended transfer : GTFS Transfer Type  for use on Connection',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTransfer(
                                                    id='gtfs:1',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            '1\tTimed transfer, waits\tGTFS Station Type for use on Connection',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTransfer(
                                                    id='gtfs:2',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            '\t2\tmin transfer tme GTFS Stop Type for use on Connection',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTransfer(
                                                    id='gtfs:3',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            '3\tNo transfer\t GTFS Station Type for use on Connection ',
                                                        ]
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
            ),
        ]
    )
)
