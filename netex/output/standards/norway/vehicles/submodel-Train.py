from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.multilingual_string import MultilingualString
from netex.models.passenger_capacity_structure import PassengerCapacityStructure
from netex.models.train import Train
from netex.models.train_component import TrainComponent
from netex.models.train_components_rel_structure import TrainComponentsRelStructure
from netex.models.train_element import TrainElement
from netex.models.train_element_type_type_enumeration import TrainElementTypeTypeEnumeration
from netex.models.train_size import TrainSize
from netex.models.train_size_enumeration import TrainSizeEnumeration


obj = Train(
    id='1',
    version='any',
    train_size=TrainSize(
        number_of_cars=1,
        train_size_type=TrainSizeEnumeration.NORMAL
    ),
    components=TrainComponentsRelStructure(
        train_component_ref_or_train_component=[
            TrainComponent(
                id='1',
                version='any',
                label=MultilingualString(
                    content=[
                        'Type 72',
                    ]
                ),
                description=MultilingualString(
                    content=[
                        'NSB Type 72',
                    ]
                ),
                choice=TrainElement(
                    id='1',
                    version='any',
                    train_element_type=TrainElementTypeTypeEnumeration.CARRIAGE,
                    fare_classes=FareClasses(
                        value=[
                            FareClassEnumeration.STANDARD_CLASS,
                        ]
                    ),
                    passenger_capacity=PassengerCapacityStructure(
                        seating_capacity=635
                    )
                )
            ),
        ]
    )
)
