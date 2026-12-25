from netex.models.entity_in_version_structure import ValidBetween
from xsdata.models.datatype import XmlDateTime


obj = ValidBetween(
    from_date=XmlDateTime(2016, 12, 11, 11, 3, 7, 0, 0),
    to_date=XmlDateTime(2017, 12, 3, 11, 3, 7, 0, 0)
)
