from ooxml.models.ct_property import CtProperty
from ooxml.models.lpwstr import Lpwstr
from ooxml.models.properties_1 import Properties1


obj = Properties1(
    property=[
        CtProperty(
            choice=Lpwstr(
                value='True'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=2,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_Enabled'
        ),
        CtProperty(
            choice=Lpwstr(
                value='72f988bf-86f1-41af-91ab-2d7cd011db47'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=3,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_SiteId'
        ),
        CtProperty(
            choice=Lpwstr(
                value='tasou@microsoft.com'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=4,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_Owner'
        ),
        CtProperty(
            choice=Lpwstr(
                value='2017-11-20T16:02:06.9553965Z'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=5,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_SetDate'
        ),
        CtProperty(
            choice=Lpwstr(
                value='General'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=6,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_Name'
        ),
        CtProperty(
            choice=Lpwstr(
                value='Microsoft Azure Information Protection'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=7,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_Application'
        ),
        CtProperty(
            choice=Lpwstr(
                value='Automatic'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=8,
            name='MSIP_Label_f42aa342-8706-4288-bd11-ebb85995028c_Extended_MSFT_Method'
        ),
        CtProperty(
            choice=Lpwstr(
                value='General'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=9,
            name='Sensitivity'
        ),
    ]
)
