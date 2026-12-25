from netex.models.access_vehicle_equipment_ref import AccessVehicleEquipmentRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.equipments_rel_structure import EquipmentsRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.vehicle import Vehicle
from netex.models.vehicle_type_ref import VehicleTypeRef
from netex.models.vehicles_in_frame_rel_structure import VehiclesInFrameRelStructure
from netex.models.wheelchair_vehicle_ref_structure import WheelchairVehicleRefStructure
from xsdata.formats.dataclass.models.generics import DerivedElement
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2020, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2020, 12, 17, 9, 30, 46, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    data_objects=DataObjectsRelStructure(
        choice=[
            ResourceFrame(
                id='tbd:SVC01',
                version='any',
                vehicles=VehiclesInFrameRelStructure(
                    vehicle=[
                        Vehicle(
                            id='test',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'SL78',
                                ]
                            ),
                            registration_number='unknown',
                            operational_number='X4533',
                            transport_organisation_ref=OperatorRef(
                                value='Ruter',
                                ref='or:ruter'
                            ),
                            transport_type_ref_or_vehicle_type_ref_or_train_ref=VehicleTypeRef(
                                value='SL78',
                                ref='vtr:SL78'
                            ),
                            actual_vehicle_equipments=EquipmentsRelStructure(
                                choice=[
                                    AccessVehicleEquipmentRef(
                                        value='',
                                        ref='aver:tramSL78'
                                    ),
                                    DerivedElement(
                                        qname='{http://www.netex.org.uk/netex}PassengerEquipmentRef',
                                        value=WheelchairVehicleRefStructure(
                                            value='',
                                            ref='per:wheelchair'
                                        ),
                                        type='{http://www.netex.org.uk/netex}WheelchairVehicleRefStructure'
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    ),
    version='1.2.2'
)
