from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Csymbol
from mathml.models.org.w3.pkg_1998.math.math_ml import Math


obj = Math(
    choice=[
        Apply(
            choice=[
                Csymbol(
                    content=[
                        'log',
                    ],
                    cd='trig1'
                ),
                Ci(
                    content=[
                        'x',
                    ]
                ),
            ]
        ),
    ]
)
