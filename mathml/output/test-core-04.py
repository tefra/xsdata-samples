from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mpadded


obj = Math(
    choice=[
        Mo(
            lspace='.0pt'
        ),
        Mo(
            lspace='0.pt'
        ),
        Mo(
            lspace='0.0pt'
        ),
        Mo(
            lspace='0pt'
        ),
        Mpadded(
            choice=[
                Mo(
                    content=[
                        '+',
                    ]
                ),
            ],
            width='.0pt'
        ),
        Mpadded(
            choice=[
                Mo(
                    content=[
                        '+',
                    ]
                ),
            ],
            width='0.pt'
        ),
        Mpadded(
            choice=[
                Mo(
                    content=[
                        '+',
                    ]
                ),
            ],
            width='0.0pt'
        ),
        Mpadded(
            choice=[
                Mo(
                    content=[
                        '+',
                    ]
                ),
            ],
            width='0pt'
        ),
    ]
)
