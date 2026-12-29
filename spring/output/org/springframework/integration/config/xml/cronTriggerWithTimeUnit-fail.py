from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import TimeUnitEnumeration


obj = Beans(
    choice=[
        Poller(
            time_unit=TimeUnitEnumeration.MILLISECONDS,
            cron='*/10 * 9-17 * * MON-FRI',
            receive_timeout='1234',
            id='pollerWithAttribute'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
