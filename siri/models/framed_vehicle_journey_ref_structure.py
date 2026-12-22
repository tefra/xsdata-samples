from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.data_frame_ref_structure import DataFrameRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FramedVehicleJourneyRefStructure:
    """
    Type for identifier of a VEHICLE JOURNEY within data Horizon of a
    service.

    :ivar data_frame_ref: Identifier of data frame within participant
        service. Used to ensure that the Reference to a DATED VEHICLE
        JOURNEY is unique with the data horizon of the service. Often
        the OPERATING DAY is used for this purpose.
    :ivar dated_vehicle_journey_ref: A reference to the dated VEHICLE
        JOURNEY that the VEHICLE is making.
    """

    data_frame_ref: DataFrameRefStructure = field(
        metadata={
            "name": "DataFrameRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    dated_vehicle_journey_ref: str = field(
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
