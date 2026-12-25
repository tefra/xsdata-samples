from netex.models.compound_train import CompoundTrain
from netex.models.multilingual_string import MultilingualString
from netex.models.train_in_compound_train_versioned_child_structure import TrainInCompoundTrainVersionedChildStructure
from netex.models.train_ref import TrainRef
from netex.models.trains_in_compound_train_rel_structure import TrainsInCompoundTrainRelStructure


obj = CompoundTrain(
    id='1',
    components=TrainsInCompoundTrainRelStructure(
        train_in_compound_train=[
            TrainInCompoundTrainVersionedChildStructure(
                id='1',
                choice=TrainRef(
                    value='',
                    ref='tr:trainname'
                ),
                label=MultilingualString(
                    content=[
                        'Passenger car',
                    ]
                )
            ),
            TrainInCompoundTrainVersionedChildStructure(
                id='2',
                choice=TrainRef(
                    value='',
                    ref='tr:trainname'
                ),
                label=MultilingualString(
                    content=[
                        'Restaurant car',
                    ]
                )
            ),
        ]
    )
)
