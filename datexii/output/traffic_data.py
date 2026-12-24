from datexii.models.alert_cdirection import AlertCDirection
from datexii.models.alert_cdirection_enum_1 import AlertCDirectionEnum1
from datexii.models.alert_cdirection_enum_2 import AlertCDirectionEnum2
from datexii.models.alert_clocation import AlertCLocation
from datexii.models.alert_cmethod4_linear import AlertCMethod4Linear
from datexii.models.alert_cmethod4_primary_point_location import AlertCMethod4PrimaryPointLocation
from datexii.models.alert_cmethod4_secondary_point_location import AlertCMethod4SecondaryPointLocation
from datexii.models.confidentiality_value_enum_1 import ConfidentialityValueEnum1
from datexii.models.confidentiality_value_enum_2 import ConfidentialityValueEnum2
from datexii.models.general_obstruction import GeneralObstruction
from datexii.models.header_information import HeaderInformation
from datexii.models.information_status_enum_1 import InformationStatusEnum1
from datexii.models.information_status_enum_2 import InformationStatusEnum2
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.linear_direction_enum_1 import LinearDirectionEnum1
from datexii.models.linear_direction_enum_2 import LinearDirectionEnum2
from datexii.models.obstruction_type_enum_1 import ObstructionTypeEnum1
from datexii.models.obstruction_type_enum_2 import ObstructionTypeEnum2
from datexii.models.offset_distance import OffsetDistance
from datexii.models.overall_period import OverallPeriod
from datexii.models.point_by_coordinates import PointByCoordinates
from datexii.models.point_coordinates import PointCoordinates
from datexii.models.point_location import PointLocation
from datexii.models.poor_environment_conditions import PoorEnvironmentConditions
from datexii.models.poor_environment_type_enum_1 import PoorEnvironmentTypeEnum1
from datexii.models.poor_environment_type_enum_2 import PoorEnvironmentTypeEnum2
from datexii.models.probability_of_occurrence_enum_1 import ProbabilityOfOccurrenceEnum1
from datexii.models.probability_of_occurrence_enum_2 import ProbabilityOfOccurrenceEnum2
from datexii.models.road_information import RoadInformation
from datexii.models.single_road_linear_location import SingleRoadLinearLocation
from datexii.models.situation import Situation
from datexii.models.situation_publication import SituationPublication
from datexii.models.supplementary_positional_description import SupplementaryPositionalDescription
from datexii.models.validity import Validity
from datexii.models.validity_status_enum_1 import ValidityStatusEnum1
from datexii.models.validity_status_enum_2 import ValidityStatusEnum2
from datexii.models.weather_related_road_condition_type_enum_1 import WeatherRelatedRoadConditionTypeEnum1
from datexii.models.weather_related_road_condition_type_enum_2 import WeatherRelatedRoadConditionTypeEnum2
from datexii.models.weather_related_road_conditions import WeatherRelatedRoadConditions
from xsdata.formats.dataclass.models.generics import DerivedElement
from xsdata.models.datatype import XmlDateTime


obj = DerivedElement(
    qname='{http://datex2.eu/schema/3/d2Payload}payload',
    value=SituationPublication(
        publication_time=XmlDateTime(2026, 12, 24, 7, 24, 4, 375000000, 0),
        publication_creator=InternationalIdentifier(
            country='FI',
            national_identifier='Fintraffic Road'
        ),
        lang='fi',
        situation=[
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    GeneralObstruction(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 7, 22, 49, 755000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 7, 22, 49, 755000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 7, 22, 49, 755000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.DEFINED_BY_VALIDITY_TIME_SPEC
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 7, 22, 49, 755000000, 0),
                                overall_end_time=XmlDateTime(2026, 12, 24, 7, 52, 49, 755000000, 0)
                            )
                        ),
                        location_reference=SingleRoadLinearLocation(
                            supplementary_positional_description=SupplementaryPositionalDescription(
                                road_information=[
                                    RoadInformation(
                                        road_name='Innanbäckintie',
                                        road_number='11114'
                                    ),
                                ]
                            ),
                            secondary_supplementary_description=SupplementaryPositionalDescription(
                                road_information=[
                                    RoadInformation(
                                        road_name='Innanbäckintie',
                                        road_number='11114'
                                    ),
                                ]
                            ),
                            alert_clinear=[
                                AlertCMethod4Linear(
                                    alert_clocation_country_code='6',
                                    alert_clocation_table_number='17',
                                    alert_clocation_table_version='1.11.45',
                                    alert_cdirection=AlertCDirection(
                                        alert_cdirection_coded=AlertCDirectionEnum2(
                                            value=AlertCDirectionEnum1.POSITIVE
                                        ),
                                        alert_caffected_direction=LinearDirectionEnum2(
                                            value=LinearDirectionEnum1.UNKNOWN
                                        )
                                    ),
                                    alert_cmethod4_primary_point_location=AlertCMethod4PrimaryPointLocation(
                                        alert_clocation=AlertCLocation(
                                            specific_location=6843
                                        ),
                                        offset_distance=OffsetDistance(
                                            offset_distance=1344
                                        )
                                    ),
                                    alert_cmethod4_secondary_point_location=AlertCMethod4SecondaryPointLocation(
                                        alert_clocation=AlertCLocation(
                                            specific_location=6844
                                        ),
                                        offset_distance=OffsetDistance(
                                            offset_distance=4637
                                        )
                                    )
                                ),
                            ]
                        ),
                        id='GUID100011843501',
                        version='1',
                        obstruction_type=[
                            ObstructionTypeEnum2(
                                value=ObstructionTypeEnum1.UNPROTECTED_ACCIDENT_AREA
                            ),
                        ]
                    ),
                ],
                id='GUID1000118435'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    GeneralObstruction(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 6, 43, 25, 973000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 6, 43, 25, 973000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 6, 43, 25, 973000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.DEFINED_BY_VALIDITY_TIME_SPEC
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 6, 43, 25, 973000000, 0),
                                overall_end_time=XmlDateTime(2026, 12, 24, 7, 13, 25, 973000000, 0)
                            )
                        ),
                        location_reference=SingleRoadLinearLocation(
                            supplementary_positional_description=SupplementaryPositionalDescription(
                                road_information=[
                                    RoadInformation(
                                        road_number='3'
                                    ),
                                ]
                            ),
                            secondary_supplementary_description=SupplementaryPositionalDescription(
                                road_information=[
                                    RoadInformation(
                                        road_number='3'
                                    ),
                                ]
                            ),
                            alert_clinear=[
                                AlertCMethod4Linear(
                                    alert_clocation_country_code='6',
                                    alert_clocation_table_number='17',
                                    alert_clocation_table_version='1.11.45',
                                    alert_cdirection=AlertCDirection(
                                        alert_cdirection_coded=AlertCDirectionEnum2(
                                            value=AlertCDirectionEnum1.POSITIVE
                                        ),
                                        alert_caffected_direction=LinearDirectionEnum2(
                                            value=LinearDirectionEnum1.UNKNOWN
                                        )
                                    ),
                                    alert_cmethod4_primary_point_location=AlertCMethod4PrimaryPointLocation(
                                        alert_clocation=AlertCLocation(
                                            specific_location=969
                                        ),
                                        offset_distance=OffsetDistance(
                                            offset_distance=773
                                        )
                                    ),
                                    alert_cmethod4_secondary_point_location=AlertCMethod4SecondaryPointLocation(
                                        alert_clocation=AlertCLocation(
                                            specific_location=970
                                        ),
                                        offset_distance=OffsetDistance(
                                            offset_distance=6376
                                        )
                                    )
                                ),
                            ]
                        ),
                        id='GUID100011843401',
                        version='1',
                        obstruction_type=[
                            ObstructionTypeEnum2(
                                value=ObstructionTypeEnum1.UNPROTECTED_ACCIDENT_AREA
                            ),
                        ]
                    ),
                ],
                id='GUID1000118434'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    GeneralObstruction(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 6, 45, 37, 26000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 6, 45, 37, 26000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 6, 45, 37, 26000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.DEFINED_BY_VALIDITY_TIME_SPEC
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 6, 45, 37, 26000000, 0),
                                overall_end_time=XmlDateTime(2026, 12, 24, 7, 15, 37, 26000000, 0)
                            )
                        ),
                        location_reference=SingleRoadLinearLocation(
                            supplementary_positional_description=SupplementaryPositionalDescription(
                                road_information=[
                                    RoadInformation(
                                        road_number='847'
                                    ),
                                ]
                            ),
                            secondary_supplementary_description=SupplementaryPositionalDescription(
                                road_information=[
                                    RoadInformation(
                                        road_number='847'
                                    ),
                                ]
                            ),
                            alert_clinear=[
                                AlertCMethod4Linear(
                                    alert_clocation_country_code='6',
                                    alert_clocation_table_number='17',
                                    alert_clocation_table_version='1.11.45',
                                    alert_cdirection=AlertCDirection(
                                        alert_cdirection_coded=AlertCDirectionEnum2(
                                            value=AlertCDirectionEnum1.POSITIVE
                                        ),
                                        alert_caffected_direction=LinearDirectionEnum2(
                                            value=LinearDirectionEnum1.UNKNOWN
                                        )
                                    ),
                                    alert_cmethod4_primary_point_location=AlertCMethod4PrimaryPointLocation(
                                        alert_clocation=AlertCLocation(
                                            specific_location=38505
                                        ),
                                        offset_distance=OffsetDistance(
                                            offset_distance=117
                                        )
                                    ),
                                    alert_cmethod4_secondary_point_location=AlertCMethod4SecondaryPointLocation(
                                        alert_clocation=AlertCLocation(
                                            specific_location=38506
                                        ),
                                        offset_distance=OffsetDistance(
                                            offset_distance=5442
                                        )
                                    )
                                ),
                            ]
                        ),
                        id='GUID100011843301',
                        version='1',
                        obstruction_type=[
                            ObstructionTypeEnum2(
                                value=ObstructionTypeEnum1.UNPROTECTED_ACCIDENT_AREA
                            ),
                        ]
                    ),
                ],
                id='GUID1000118433'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    PoorEnvironmentConditions(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 4, 38, 45, 488000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 4, 38, 45, 597000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 4, 38, 45, 488000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.ACTIVE
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 4, 38, 45, 488000000, 0)
                            )
                        ),
                        location_reference=PointLocation(
                            point_by_coordinates=PointByCoordinates(
                                bearing=0,
                                point_coordinates=PointCoordinates(
                                    latitude=7667843.0,
                                    longitude=256052.0
                                )
                            )
                        ),
                        id='GUID100011842501',
                        version='1',
                        poor_environment_type=[
                            PoorEnvironmentTypeEnum2(
                                value=PoorEnvironmentTypeEnum1.BAD_WEATHER
                            ),
                        ]
                    ),
                ],
                id='GUID1000118425'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    WeatherRelatedRoadConditions(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 4, 21, 43, 692000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 4, 21, 44, 856000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 4, 21, 43, 692000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.ACTIVE
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 4, 21, 43, 692000000, 0)
                            )
                        ),
                        location_reference=PointLocation(
                            point_by_coordinates=PointByCoordinates(
                                bearing=0,
                                point_coordinates=PointCoordinates(
                                    latitude=6977343.0,
                                    longitude=534326.0
                                )
                            )
                        ),
                        id='GUID100011841801',
                        version='1',
                        weather_related_road_condition_type=[
                            WeatherRelatedRoadConditionTypeEnum2(
                                value=WeatherRelatedRoadConditionTypeEnum1.SLIPPERY
                            ),
                        ]
                    ),
                ],
                id='GUID1000118418'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    WeatherRelatedRoadConditions(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 3, 54, 26, 261000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 3, 54, 27, 16000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 3, 54, 26, 261000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.ACTIVE
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 3, 54, 26, 261000000, 0)
                            )
                        ),
                        location_reference=PointLocation(
                            point_by_coordinates=PointByCoordinates(
                                bearing=0,
                                point_coordinates=PointCoordinates(
                                    latitude=6983618.0,
                                    longitude=535793.0
                                )
                            )
                        ),
                        id='GUID100011840201',
                        version='1',
                        weather_related_road_condition_type=[
                            WeatherRelatedRoadConditionTypeEnum2(
                                value=WeatherRelatedRoadConditionTypeEnum1.SLIPPERY
                            ),
                        ]
                    ),
                ],
                id='GUID1000118402'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    WeatherRelatedRoadConditions(
                        situation_record_creation_time=XmlDateTime(2026, 12, 24, 3, 26, 16, 190000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 24, 3, 26, 19, 264000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 24, 3, 26, 16, 190000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.ACTIVE
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 24, 3, 26, 16, 190000000, 0)
                            )
                        ),
                        location_reference=PointLocation(
                            point_by_coordinates=PointByCoordinates(
                                bearing=0,
                                point_coordinates=PointCoordinates(
                                    latitude=6977941.0,
                                    longitude=534222.0
                                )
                            )
                        ),
                        id='GUID100011839801',
                        version='1',
                        weather_related_road_condition_type=[
                            WeatherRelatedRoadConditionTypeEnum2(
                                value=WeatherRelatedRoadConditionTypeEnum1.SLIPPERY
                            ),
                        ]
                    ),
                ],
                id='GUID1000118398'
            ),
            Situation(
                header_information=HeaderInformation(
                    confidentiality=ConfidentialityValueEnum2(
                        value=ConfidentialityValueEnum1.NO_RESTRICTION
                    ),
                    information_status=InformationStatusEnum2(
                        value=InformationStatusEnum1.REAL
                    )
                ),
                situation_record=[
                    WeatherRelatedRoadConditions(
                        situation_record_creation_time=XmlDateTime(2026, 12, 13, 10, 37, 43, 605000000, 0),
                        situation_record_version_time=XmlDateTime(2026, 12, 13, 10, 37, 43, 819000000, 0),
                        situation_record_first_supplier_version_time=XmlDateTime(2026, 12, 13, 10, 37, 43, 605000000, 0),
                        probability_of_occurrence=ProbabilityOfOccurrenceEnum2(
                            value=ProbabilityOfOccurrenceEnum1.CERTAIN
                        ),
                        safety_related_message=True,
                        validity=Validity(
                            validity_status=ValidityStatusEnum2(
                                value=ValidityStatusEnum1.ACTIVE
                            ),
                            validity_time_specification=OverallPeriod(
                                overall_start_time=XmlDateTime(2026, 12, 13, 10, 37, 43, 605000000, 0)
                            )
                        ),
                        location_reference=PointLocation(
                            point_by_coordinates=PointByCoordinates(
                                bearing=0,
                                point_coordinates=PointCoordinates(
                                    latitude=7228877.0,
                                    longitude=426216.0
                                )
                            )
                        ),
                        id='GUID100011373801',
                        version='1',
                        weather_related_road_condition_type=[
                            WeatherRelatedRoadConditionTypeEnum2(
                                value=WeatherRelatedRoadConditionTypeEnum1.SLIPPERY
                            ),
                        ]
                    ),
                ],
                id='GUID1000113738'
            ),
        ]
    ),
    type='{http://datex2.eu/schema/3/situation}SituationPublication'
)
