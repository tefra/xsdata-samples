from decimal import Decimal
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.destination_display_view import DestinationDisplayView
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.onward_service_link_view import OnwardServiceLinkView
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2011, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2011, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example of GTFS Stop times data  (stop_times.txt file)',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            TimetableFrame(
                id='mygtfsxm:DTA',
                version='any',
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
                vehicle_journeys=JourneysInFrameRelStructure(
                    choice=[
                        ServiceJourney(
                            id='mygtfsxm:STBA',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:STBA-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:STAGECOACH'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 0, 0, 0),
                                            for_alighting=False
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 0, 0, 0)
                                        ),
                                        destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                            name=MultilingualString(
                                                content=[
                                                    'Nye CountyAirport',
                                                ]
                                            )
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:STBA-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        onward_service_link_ref_or_onward_service_link_view=OnwardServiceLinkView(
                                            distance=Decimal(5)
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 20, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 20, 0, 0),
                                            for_boarding=False,
                                            is_flexible=True
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:CITY1',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:CITY1-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:STAGECOACH'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY1-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:NANAA'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 5, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 7, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY1-3',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:NADAV'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 12, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 14, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY1-4',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:DADAN'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 19, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 21, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY1-5',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:EMSI'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 26, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 28, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:CITY2',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:CITY2-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:EMSI'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 28, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 30, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY2-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:DADAN'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 35, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 37, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY2-3',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:NADAV'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 42, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 44, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY2-4',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:NANAA'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 49, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 51, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:CITY2-5',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:STAGECOACH'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(6, 56, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(6, 58, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:AB1',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:AB1-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(8, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(8, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:AB1-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BULLFROG'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(8, 10, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(8, 15, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:AB2',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:AB2-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BULLFROG'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(12, 5, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(12, 5, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:AB2-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(12, 15, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(12, 15, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:BFC1',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:BFC1-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BULLFROG'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(8, 20, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(8, 20, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:BFC1-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:FUR_CREEK_RES'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(9, 20, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(9, 20, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:BFC2',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:BFC2-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:FUR_CREEK_RES'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(11, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(11, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:BFC2-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BULLFROG'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(12, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(12, 0, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:AAMV1',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:AAMV1-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(8, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(8, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:AAMV1-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:AMV'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(9, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(9, 0, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:AAMV2',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:AAMV2-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:AMV'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(10, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(10, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:AAMV2-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(11, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(11, 0, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:AAMV3',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:AAMV3-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(13, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(13, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:AAMV3-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:AMV'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(14, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(14, 0, 0, 0)
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceJourney(
                            id='mygtfsxm:AAMV4',
                            version='any',
                            calls=CallsRelStructure(
                                call=[
                                    Call(
                                        id='mygtfsxm:AAMV4-1',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:AMV'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(15, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(15, 0, 0, 0)
                                        )
                                    ),
                                    Call(
                                        id='mygtfsxm:AAMV4-2',
                                        version='any',
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                            value='',
                                            ref='mygtfsxm:BEATTY_AIRPORT'
                                        ),
                                        arrival=ArrivalStructure(
                                            time=XmlTime(16, 0, 0, 0)
                                        ),
                                        departure=DepartureStructure(
                                            time=XmlTime(16, 0, 0, 0)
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
