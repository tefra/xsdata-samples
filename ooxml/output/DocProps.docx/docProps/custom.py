from ooxml.models.ct_property import CtProperty
from ooxml.models.lpwstr import Lpwstr
from ooxml.models.properties_1 import Properties1


obj = Properties1(
    property=[
        CtProperty(
            choice=Lpwstr(
                value='Eric White'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=2,
            name='Checked by'
        ),
        CtProperty(
            choice=Lpwstr(
                value='English'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=3,
            name='Language'
        ),
    ]
)
