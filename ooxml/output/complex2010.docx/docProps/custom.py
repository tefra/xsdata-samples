from ooxml.models.ct_property import CtProperty
from ooxml.models.lpwstr import Lpwstr
from ooxml.models.properties_1 import Properties1


obj = Properties1(
    property=[
        CtProperty(
            choice=Lpwstr(
                value='citrus 011'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=2,
            name='Microsoft Theme'
        ),
    ]
)
