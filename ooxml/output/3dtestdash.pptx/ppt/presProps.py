from ooxml.models.ct_extension_2 import CtExtension2
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.presentation_pr import PresentationPr
from xsdata.formats.dataclass.models.generics import AnyElement


obj = PresentationPr(
    ext_lst=CtExtensionList2(
        ext=[
            CtExtension2(
                any_element=[
                    AnyElement(
                        qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}discardImageEditData',
                        text='',
                        attributes={
                            'val': '0',
                        }
                    ),
                ],
                uri='{E76CE94A-603C-4142-B9EB-6D1370010A27}'
            ),
            CtExtension2(
                any_element=[
                    AnyElement(
                        qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}defaultImageDpi',
                        text='',
                        attributes={
                            'val': '32767',
                        }
                    ),
                ],
                uri='{D31A062A-798A-4329-ABDD-BBA856620510}'
            ),
            CtExtension2(
                any_element=[
                    AnyElement(
                        qname='{http://schemas.microsoft.com/office/powerpoint/2012/main}chartTrackingRefBased',
                        text='',
                        attributes={
                            'val': '1',
                        }
                    ),
                ],
                uri='{FD5EFAAD-0ECE-453E-9831-46B23BE46B34}'
            ),
        ]
    )
)
