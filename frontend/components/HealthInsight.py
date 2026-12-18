from enum import Enum

class HealthStatus(Enum):
    GOOD = "Good"
    MODERATE = "Moderate"
    SEVERE = "Severe"


class HealthInsight:
    def __init__(self, text: str, status: HealthStatus):
        self.__text = text
        self.__status = status

    @property
    def text(self) -> str:
        return self.__text

    @property
    def status(self) -> HealthStatus:
        return self.__status