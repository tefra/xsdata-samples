from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay_assignment_view import QuayAssignmentView
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2011, 3, 24, 17, 4, 40, 873000000, 60),
    participant_ref=ParticipantRef(
        value='ERA001'
    ),
    description=MultilingualString(
        content=[
            'Example for the mapping of simple timetables',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='uic:Cf_01',
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='tap',
                            xmlns_url='http://www.era.eu/codes',
                            description=MultilingualString(
                                content=[
                                    'European Rail Authority',
                                ]
                            )
                        ),
                        Codespace(
                            id='uic',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
                                ]
                            )
                        ),
                        Codespace(
                            id='uicresp',
                            xmlns='uicresp',
                            xmlns_url='http://www.uic.org/responsibilities/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
                                ]
                            )
                        ),
                        Codespace(
                            id='uicorg',
                            xmlns='uicorg',
                            xmlns_url='http://www.uic.org/organisations/',
                            description=MultilingualString(
                                content=[
                                    'UIC organisation codes  ',
                                ]
                            )
                        ),
                        Codespace(
                            id='uicloc',
                            xmlns='uicloc',
                            xmlns_url='http://www.uic.orglocations/',
                            description=MultilingualString(
                                content=[
                                    'UIC location codes  ',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='uic'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='tap:ServiceCalendarFrame',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='2011-02-07+2011-08-26',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-11+2011-05-06',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 5, 6, 0, 0, 0),
                                        valid_day_bits='1001111100111110011111001111100111110011111001111100111110011111001111100011110001111'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-07+2011-08-29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-07+2011-08-26B',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-07-09+2011-08-27',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 9, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-12+2011-07-02',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 2, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-06+2011-08-29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000001100000110000011000001100000110000011000001100000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-12+2011-08-26',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='1011111101111110111111011111101111110111111011111101111110111111011111101111110011111011111101111110111111001111101111110111111011111101111110111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-13+2011-08-29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-12+2011-08-27',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-11+2011-08-29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-02-11+2011-08-29C',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='00100000010000001000000100000010000001000000100000000000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='2011-04-03+2011-04-03',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        valid_day_bits='1'
                                    ),
                                    UicOperatingPeriod(
                                        id='X31',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X01',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 25, 0, 0, 0),
                                        valid_day_bits='0001111000111100011110001111000111100011110001111000111100011110001111000011100001110001111000111100011110000111000111100011110001111000111100011110001111000111100011110001111000111100011110001111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X03',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='0100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X04',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X05',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 3, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X06',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 6, 26, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000000000000100000010000001100000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X07',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        valid_day_bits='1'
                                    ),
                                    UicOperatingPeriod(
                                        id='X08',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X09',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='10011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X10',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1100000110000011000001100000110000011000001100000110000011000001100000111000011100001100000110000011000001110000110000011000001100000110000011000001100000110000011000001100000110000011000001100000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X11',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X12',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 8, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='11110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X13',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X14',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X15',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='1111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X16',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 2, 0, 0, 0),
                                        valid_day_bits='101111110111111011111101111110111111011111101111110111111011111101111110111111001111101111110111111011111100111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X17',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 28, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001100000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X18',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X19',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 14, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='11111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X20',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1100000110000011000001100000110000011000001100000110000011000001100000111000011100001100000110000011000001110000110000011000001100000110000011000001100000110000011000001100000110000011000001100000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X21',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X22',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X23',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X24',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 5, 9, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='11111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X25',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 5, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X26',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X27',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 1, 0, 0, 0),
                                        valid_day_bits='100111110011111001111100111110011111001111100111110011111001111100111110001111000111100111110011111001111100011110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X28',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='110111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111100111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X30',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='31',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 1, 0, 0, 0),
                                        valid_day_bits='100111110011111001111100111110011111001111100111110011111001111100111110001111000111100111110011111001111100011110011111000111100111110011111'
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:00199121',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:00199121',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:00199121',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(10, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-07+2011-08-26'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:00199121-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199121-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199121-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:00199115',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:00199115',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 5, 6, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 26, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-11+2011-05-06'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:00199115-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199115-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:00199129',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:00199129',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        departure_time=XmlTime(12, 53, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-07+2011-08-29'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:00199129-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199129-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 53, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199129-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 28, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199129-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:00199129-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199129-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199129-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(13, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-07+2011-08-26B'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199129-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199129-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199129-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199129-2-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199181',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199181',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 9, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-07-09+2011-08-27'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199181-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199181-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199181-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 16, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199181-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 39, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199181-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199181-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 2, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-12+2011-07-02'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199181-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199181-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199181-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199163',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199163',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(21, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-06+2011-08-29'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199163-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199163-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199163-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199163-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199161',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199161',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-12+2011-08-26'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199161-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199161-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199161-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199161-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199158',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199158',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(21, 29, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-13+2011-08-29'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199158-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199158-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199158-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 1, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199158-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 39, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199158-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199158-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(21, 54, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-12+2011-08-27'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199158-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199158-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199158-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0199157',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199157',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199157',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(19, 23, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-11+2011-08-29'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0199157-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0199157-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 23, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0199157-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0199157-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0199157-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199154',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199154',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199154',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(18, 53, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-02-11+2011-08-29C'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199154-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 53, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 51, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:004',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199154-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199154-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 4, 3, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 51, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='2011-04-03+2011-04-03'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:004-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:004-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 51, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:004-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199154-3',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199154-3',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199154-3',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 29, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X31'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199154-3-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-3-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-3-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199154-4',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199154-4',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199154-4',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 25, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 29, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X01'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199154-4-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-4-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-4-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199154-4-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 37, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199153',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199153',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199153',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(18, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X03'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199153-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199153-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199153-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199153-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199153-1',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199153-1',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199153-1',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(18, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X04'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199153-1-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199153-1-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199153-1-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 33, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199153-1-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199149',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199149',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199149',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 3, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X05'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199149-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 33, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 6, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199149-1',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199149-1',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199149-1',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 6, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X06'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199149-1-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-1-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-1-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-1-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 33, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-1-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199149-2',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199149-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199149-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 4, 3, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X07'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199149-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199149-2-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199148',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199148',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199148',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(19, 24, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X08'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199148-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199148-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199148-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199145',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199145',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199145',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(16, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X09'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199145-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199145-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199145-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199145-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199144',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199144',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199144',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 59, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X10'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199144-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199144-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199144-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199144-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 11, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:0:0199141',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199141',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199141',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(15, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X11'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199141-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199141-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199141-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uicvj:001',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:0:0199139',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199139',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 8, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(15, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X12'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199139-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199139-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199139-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199138',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199138',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(16, 54, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X13'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199138-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199138-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199138-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199137',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199137',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(14, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X14'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199137-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199137-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199137-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199137-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199137-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199132',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199132',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(13, 12, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X15'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199132-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199132-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199132-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199132-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199132-3',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199132-3',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 2, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(13, 12, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X16'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199132-3-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199132-3-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199132-3-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199132-3-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199116-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199130',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 28, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X17'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199116-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-2-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199126',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199126',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(11, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X18'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199126-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199126-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199126-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199126-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 31, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199126-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 12, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199116-3',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199120',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 14, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 41, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X19'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199116-3-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-3-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 41, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-3-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-3-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199119',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199119',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(10, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X20'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199119-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199119-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199119-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199116',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199116',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X21'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199116-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199116-5',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199116-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X22'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199116-5-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-5-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-5-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199116-5-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199114',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199114',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X23'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199114-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199114-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 25, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199114-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199114-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199113',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199113',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 5, 9, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 59, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X24'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199113-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199113-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199113-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199113-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 5, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 58, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X25'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199113-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199113-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199113-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199112',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199112',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 54, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X26'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199112-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199112-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199112-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 27, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199112-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199112-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 1, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(10, 27, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X27'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199112-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199112-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 27, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199110',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199110',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(7, 12, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X28'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199110-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199110-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199110-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199110-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199110-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199109',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199109',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(7, 24, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X29'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199109-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199109-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199109-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199109-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199108',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199108',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(6, 33, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X30'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199108-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 33, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 55, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 7, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 42, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:0:0199108-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uicvj:0:0199108-2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 1, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(6, 33, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='31'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:0:0199108-2-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-2-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 33, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-2-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 55, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True,
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-2-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-2-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 7, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:0:0199108-2-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 42, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        choice=QuayAssignmentView(

                                                        )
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
