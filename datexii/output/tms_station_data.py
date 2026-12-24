from datexii.models.confidentiality_value_enum_1 import ConfidentialityValueEnum1
from datexii.models.confidentiality_value_enum_2 import ConfidentialityValueEnum2
from datexii.models.header_information import HeaderInformation
from datexii.models.information_status_enum_1 import InformationStatusEnum1
from datexii.models.information_status_enum_2 import InformationStatusEnum2
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.measured_data_publication import MeasuredDataPublication
from datexii.models.measurement_or_calculation_time import MeasurementOrCalculationTime
from datexii.models.measurement_site_table_versioned_reference_1 import MeasurementSiteTableVersionedReference1
from datexii.models.measurement_site_versioned_reference_1 import MeasurementSiteVersionedReference1
from datexii.models.single_physical_quantity import SinglePhysicalQuantity
from datexii.models.site_measurements import SiteMeasurements
from datexii.models.site_measurements_index_physical_quantity import SiteMeasurementsIndexPhysicalQuantity
from datexii.models.speed_value import SpeedValue
from datexii.models.time_meaning_enum_1 import TimeMeaningEnum1
from datexii.models.time_meaning_enum_2 import TimeMeaningEnum2
from datexii.models.traffic_flow import TrafficFlow
from datexii.models.traffic_speed import TrafficSpeed
from datexii.models.vehicle_flow_value import VehicleFlowValue
from xsdata.formats.dataclass.models.generics import DerivedElement
from xsdata.models.datatype import XmlDateTime


obj = DerivedElement(
    qname='{http://datex2.eu/schema/3/d2Payload}payload',
    value=MeasuredDataPublication(
        publication_time=XmlDateTime(2026, 12, 24, 8, 7, 55, 0, 0),
        publication_creator=InternationalIdentifier(
            country='FI',
            national_identifier='Fintraffic'
        ),
        lang='fi',
        measurement_site_table_reference=[
            MeasurementSiteTableVersionedReference1(
                id='TMS_STATIONS'
            ),
        ],
        header_information=HeaderInformation(
            confidentiality=ConfidentialityValueEnum2(
                value=ConfidentialityValueEnum1.NO_RESTRICTION
            ),
            information_status=InformationStatusEnum2(
                value=InformationStatusEnum1.REAL
            )
        ),
        site_measurements=[
            SiteMeasurements(
                measurement_site_reference=MeasurementSiteVersionedReference1(
                    id='23001',
                    version='2026-11-11T08:27:49Z'
                ),
                physical_quantity=[
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficFlow(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                                ),
                                vehicle_flow=VehicleFlowValue(
                                    vehicle_flow_rate=357
                                )
                            )
                        ),
                        index=1
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficFlow(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                                ),
                                vehicle_flow=VehicleFlowValue(
                                    vehicle_flow_rate=193
                                )
                            )
                        ),
                        index=2
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficSpeed(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                                ),
                                average_vehicle_speed=SpeedValue(
                                    speed=105.0
                                )
                            )
                        ),
                        index=3
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficSpeed(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                                ),
                                average_vehicle_speed=SpeedValue(
                                    speed=104.0
                                )
                            )
                        ),
                        index=4
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficFlow(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 50, 0, 0)
                                ),
                                vehicle_flow=VehicleFlowValue(
                                    vehicle_flow_rate=516
                                )
                            )
                        ),
                        index=5
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficFlow(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                                ),
                                vehicle_flow=VehicleFlowValue(
                                    vehicle_flow_rate=204
                                )
                            )
                        ),
                        index=6
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficSpeed(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 50, 0, 0)
                                ),
                                average_vehicle_speed=SpeedValue(
                                    speed=104.0
                                )
                            )
                        ),
                        index=7
                    ),
                    SiteMeasurementsIndexPhysicalQuantity(
                        physical_quantity=SinglePhysicalQuantity(
                            basic_data=TrafficSpeed(
                                measurement_or_calculation_time=MeasurementOrCalculationTime(
                                    time_meaning=TimeMeaningEnum2(
                                        value=TimeMeaningEnum1.END_TIME
                                    ),
                                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                                ),
                                average_vehicle_speed=SpeedValue(
                                    speed=104.0
                                )
                            )
                        ),
                        index=8
                    ),
                ],
                measurement_time_default=MeasurementOrCalculationTime(
                    time_meaning=TimeMeaningEnum2(
                        value=TimeMeaningEnum1.END_TIME
                    ),
                    time_value=XmlDateTime(2026, 12, 24, 8, 7, 51, 0, 0)
                )
            ),
        ]
    ),
    type='{http://datex2.eu/schema/3/roadTrafficData}MeasuredDataPublication'
)
