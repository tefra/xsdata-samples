from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.audible_signals_available import AudibleSignalsAvailable
from netex.models.climate_control_enumeration import ClimateControlEnumeration
from netex.models.climate_control_list import ClimateControlList
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.line import Line
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale import Locale
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.notice_assignment_view import NoticeAssignmentView
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.presentation_structure import PresentationStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.timetable_frame_ref import TimetableFrameRef
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.type_of_notice_ref import TypeOfNoticeRef
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from netex.models.visual_signs_available import VisualSignsAvailable
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2025, 4, 20, 16, 44, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2025, 4, 20, 16, 44, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='acs:CAL_02',
                                version='any',
                                from_date=XmlDateTime(2025, 5, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        TimetableFrameRef(
                            value='REQUEST',
                            ref='acs:TimetableFrameTIM_25_O'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Simple example of a line with facilities and a line without',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='acs:ACS@Line_24',
                version='1.0',
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mybus'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:ACS@Line_24@Network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'List of stops fo the bus line 24',
                                ]
                            ),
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
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='acs:ACS@Common_Resources'
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:LN_24',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 24 Alpha to Charley',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 24',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='24'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='acs:ACS'
                                        ),
                                        presentation=PresentationStructure(
                                            colour=b'\x00\x81,',
                                            colour_name='RGB:0 129 44',
                                            text_colour=b'\xff\xff\xff'
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='acs:ACS@Accessibility:24',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='acs:ACS@Accessibility:24',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    audible_signals_available=AudibleSignalsAvailable(

                                                    ),
                                                    visual_signs_available=VisualSignsAvailable(

                                                    )
                                                )
                                            )
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='acs:ACS@Facilities',
                                                    version='any',
                                                    climate_control_list=ClimateControlList(
                                                        value=[
                                                            ClimateControlEnumeration.AIR_CONDITIONING,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        notice_assignments=NoticeAssignmentsRelStructure(
                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                NoticeAssignmentView(
                                                    id='acs:ACS@Notices',
                                                    mark='Timetables for the line 24',
                                                    mark_url='https://mybuses.eu/timetables/line_24.pdf',
                                                    type_of_notice_ref=TypeOfNoticeRef(
                                                        value='',
                                                        ref='PDFTimetable'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                    Line(
                                        id='myski:LN_25',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 25 Delta to Gamma',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 25',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='25'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='acs:ACS'
                                        ),
                                        presentation=PresentationStructure(
                                            colour=b')\x00\x81',
                                            colour_name='RGB:41 0 129',
                                            text_colour=b'\xff\xff\xff'
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='acs:ACS@Accessibility:25',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='acs:ACS@Accessibility:25',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    audible_signals_available=AudibleSignalsAvailable(

                                                    ),
                                                    visual_signs_available=VisualSignsAvailable(

                                                    )
                                                )
                                            )
                                        ),
                                        notice_assignments=NoticeAssignmentsRelStructure(
                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                NoticeAssignmentView(
                                                    id='acs:ACS@Notices',
                                                    mark='Timetables for the line 25',
                                                    mark_url='https://mybuses.eu/timetables/line_25.pdf',
                                                    type_of_notice_ref=TypeOfNoticeRef(
                                                        value='',
                                                        ref='PDFTimetable'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='acs:ACS@Common_Resources',
                            version='1.0',
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='acs',
                                        xmlns='acs',
                                        xmlns_url='http://autocarssuperbe.fr',
                                        description=MultilingualString(
                                            content=[
                                                'Service data ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='acs'
                                )
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='acs:ACS',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Autocars superbe',
                                            ]
                                        ),
                                        locale=Locale(
                                            default_language='fr'
                                        ),
                                        contact_details=ContactStructure(
                                            phone='+33-1-675-9876',
                                            url='http://autocarssuperbe.fr'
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
