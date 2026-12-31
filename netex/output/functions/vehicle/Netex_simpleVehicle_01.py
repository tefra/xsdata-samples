from decimal import Decimal
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.infrastructure_frame import InfrastructureFrame
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_capacity_structure import PassengerCapacityStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.vehicle import Vehicle
from netex.models.vehicle_ref import VehicleRef
from netex.models.vehicle_type import VehicleType
from netex.models.vehicle_type_ref import VehicleTypeRef
from netex.models.vehicle_types_in_frame_rel_structure import VehicleTypesInFrameRelStructure
from netex.models.vehicles_in_frame_rel_structure import VehiclesInFrameRelStructure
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
                                id='xj:cf_12',
                                version='any',
                                from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    type_of_frame_ref=TypeOfFrameRef(
                        value='REQUEST',
                        ref='xj:MyVsFrame'
                    )
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Example  of simple vehicle schedule  frame with tblocks',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='xj:cf_12',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='xj:Cnd001',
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
                version='1',
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='xj:TypeOfFrame:MyVsFrame'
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
                        Codespace(
                            id='xj',
                            xmlns='xj',
                            xmlns_url='http://www.borninabahn.de',
                            description=MultilingualString(
                                content=[
                                    ' OtherStop data  data',
                                ]
                            )
                        ),
                        Codespace(
                            id='kx',
                            xmlns='kx',
                            xmlns_url='http://www.ksx.com'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='kx'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='HAV:ResourceFrame:1',
                            version='1',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='HAV:Operator:999523587',
                                        version='1'
                                    ),
                                ]
                            ),
                            vehicles=VehiclesInFrameRelStructure(
                                vehicle=[
                                    Vehicle(
                                        id='HAV:Vehicle:1',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'MS Havila Capella',
                                            ]
                                        ),
                                        operational_number='9865570',
                                        transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='1',
                                            ref='HAV:Operator:999523587'
                                        ),
                                        transport_type_ref_or_vehicle_type_ref_or_train_ref=VehicleTypeRef(
                                            value='',
                                            version='1',
                                            ref='HAV:VehicleType:1'
                                        )
                                    ),
                                    Vehicle(
                                        id='HAV:Vehicle:2',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'MS Havila Castor',
                                            ]
                                        ),
                                        operational_number='9865582',
                                        transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='1',
                                            ref='HAV:Operator:999523587'
                                        ),
                                        transport_type_ref_or_vehicle_type_ref_or_train_ref=VehicleTypeRef(
                                            value='',
                                            version='1',
                                            ref='HAV:VehicleType:1'
                                        )
                                    ),
                                    Vehicle(
                                        id='HAV:Vehicle:3',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'MS Havila Polaris',
                                            ]
                                        ),
                                        operational_number='9873759',
                                        transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='1',
                                            ref='HAV:Operator:999523587'
                                        ),
                                        transport_type_ref_or_vehicle_type_ref_or_train_ref=VehicleTypeRef(
                                            value='',
                                            version='1',
                                            ref='HAV:VehicleType:1'
                                        )
                                    ),
                                    Vehicle(
                                        id='HAV:Vehicle:4',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'MS Havila Pollux',
                                            ]
                                        ),
                                        operational_number='9873761',
                                        transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='1',
                                            ref='HAV:Operator:999523587'
                                        ),
                                        transport_type_ref_or_vehicle_type_ref_or_train_ref=VehicleTypeRef(
                                            value='',
                                            version='1',
                                            ref='HAV:VehicleType:1'
                                        )
                                    ),
                                ]
                            )
                        ),
                        InfrastructureFrame(
                            id='HAV:InfrastructureFrame:1',
                            version='1',
                            vehicle_types=VehicleTypesInFrameRelStructure(
                                transport_type_dummy_or_train_dummy=[
                                    VehicleType(
                                        id='HAV:VehicleType:1',
                                        created=XmlDateTime(2022, 9, 21, 11, 41, 0, 900000000),
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'Model',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Hybrid cruise vessel',
                                            ]
                                        ),
                                        self_propelled=True,
                                        passenger_capacity=PassengerCapacityStructure(
                                            id='HAV:PassengerCapacity:1',
                                            version='1',
                                            total_capacity=640
                                        ),
                                        low_floor=True,
                                        has_lift_or_ramp=True,
                                        length=Decimal(124),
                                        width=Decimal(22)
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='HAV:TimetableFrame:1',
                            version='1',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='SJ1',
                                        version='1',
                                        rolling_stock_item_ref_or_vehicle_ref=VehicleRef(
                                            value='',
                                            ref='HAV:Vehicle:4'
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
