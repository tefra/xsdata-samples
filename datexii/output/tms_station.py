from datexii.models.computation_method_enum_1 import ComputationMethodEnum1
from datexii.models.computation_method_enum_2 import ComputationMethodEnum2
from datexii.models.confidentiality_value_enum_1 import ConfidentialityValueEnum1
from datexii.models.confidentiality_value_enum_2 import ConfidentialityValueEnum2
from datexii.models.header_information import HeaderInformation
from datexii.models.information_status_enum_1 import InformationStatusEnum1
from datexii.models.information_status_enum_2 import InformationStatusEnum2
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.measured_or_derived_data_type_enum_1 import MeasuredOrDerivedDataTypeEnum1
from datexii.models.measured_or_derived_data_type_enum_2 import MeasuredOrDerivedDataTypeEnum2
from datexii.models.measurement_site import MeasurementSite
from datexii.models.measurement_site_index_measurement_specific_characteristics import MeasurementSiteIndexMeasurementSpecificCharacteristics
from datexii.models.measurement_site_table import MeasurementSiteTable
from datexii.models.measurement_site_table_publication import MeasurementSiteTablePublication
from datexii.models.measurement_specific_characteristics import MeasurementSpecificCharacteristics
from datexii.models.multilingual_string import MultilingualString
from datexii.models.multilingual_string_value import MultilingualStringValue
from datexii.models.point_by_coordinates import PointByCoordinates
from datexii.models.point_coordinates import PointCoordinates
from datexii.models.point_location import PointLocation
from datexii.models.vehicle_characteristics import VehicleCharacteristics
from datexii.models.vehicle_type_enum_1 import VehicleTypeEnum1
from datexii.models.vehicle_type_enum_2 import VehicleTypeEnum2
from xsdata.formats.dataclass.models.generics import DerivedElement
from xsdata.models.datatype import XmlDateTime


obj = DerivedElement(
    qname='{http://datex2.eu/schema/3/d2Payload}payload',
    value=MeasurementSiteTablePublication(
        publication_time=XmlDateTime(2026, 11, 11, 8, 27, 49, 0, 0),
        publication_creator=InternationalIdentifier(
            country='FI',
            national_identifier='Fintraffic'
        ),
        lang='fi',
        header_information=HeaderInformation(
            confidentiality=ConfidentialityValueEnum2(
                value=ConfidentialityValueEnum1.NO_RESTRICTION
            ),
            information_status=InformationStatusEnum2(
                value=InformationStatusEnum1.REAL
            )
        ),
        measurement_site_table=[
            MeasurementSiteTable(
                measurement_site_table_identification='TMS_STATIONS',
                measurement_site=[
                    MeasurementSite(
                        measurement_site_record_version_time=XmlDateTime(2026, 11, 11, 8, 27, 49, 0, 0),
                        measurement_site_name=MultilingualString(
                            values=MultilingualString.Values(
                                value=[
                                    MultilingualStringValue(
                                        value='vt7_Rita',
                                        lang='fi'
                                    ),
                                    MultilingualStringValue(
                                        value='Väg 7 Borgå, Rita',
                                        lang='sv'
                                    ),
                                    MultilingualStringValue(
                                        value='Road 7 Porvoo, Rita',
                                        lang='en'
                                    ),
                                ]
                            )
                        ),
                        measurement_site_identification='vt7_Rita',
                        measurement_specific_characteristics=[
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.ARITHMETIC_AVERAGE_OF_SAMPLES_IN_ATIME_PERIOD
                                    ),
                                    period=3600.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_FLOW
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=1
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.ARITHMETIC_AVERAGE_OF_SAMPLES_IN_ATIME_PERIOD
                                    ),
                                    period=3600.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_FLOW
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=2
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.ARITHMETIC_AVERAGE_OF_SAMPLES_IN_ATIME_PERIOD
                                    ),
                                    period=3600.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_SPEED
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=3
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.ARITHMETIC_AVERAGE_OF_SAMPLES_IN_ATIME_PERIOD
                                    ),
                                    period=3600.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_SPEED
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=4
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.MOVING_AVERAGE_OF_SAMPLES
                                    ),
                                    period=300.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_FLOW
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=5
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.MOVING_AVERAGE_OF_SAMPLES
                                    ),
                                    period=300.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_FLOW
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=6
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.MOVING_AVERAGE_OF_SAMPLES
                                    ),
                                    period=300.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_SPEED
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=7
                            ),
                            MeasurementSiteIndexMeasurementSpecificCharacteristics(
                                measurement_specific_characteristics=MeasurementSpecificCharacteristics(
                                    accuracy=99.0,
                                    computation_method=ComputationMethodEnum2(
                                        value=ComputationMethodEnum1.MOVING_AVERAGE_OF_SAMPLES
                                    ),
                                    period=300.0,
                                    specific_measurement_value_type=MeasuredOrDerivedDataTypeEnum2(
                                        value=MeasuredOrDerivedDataTypeEnum1.TRAFFIC_SPEED
                                    ),
                                    specific_vehicle_characteristics=VehicleCharacteristics(
                                        vehicle_type=[
                                            VehicleTypeEnum2(
                                                value=VehicleTypeEnum1.ANY_VEHICLE
                                            ),
                                        ]
                                    )
                                ),
                                index=8
                            ),
                        ],
                        measurement_site_location=PointLocation(
                            point_by_coordinates=PointByCoordinates(
                                bearing=60,
                                point_coordinates=PointCoordinates(
                                    latitude=6698571.0,
                                    longitude=427830.0
                                )
                            )
                        ),
                        id='23001',
                        version='2026-11-11T08:27:49Z'
                    ),
                ],
                id='TMS_STATIONS',
                version='2026-11-11T08:27:49Z'
            ),
        ]
    ),
    type='{http://datex2.eu/schema/3/roadTrafficData}MeasurementSiteTablePublication'
)
