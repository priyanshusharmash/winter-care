class Question:
    def __init__(
        self,
        id: int,
        text: str,
        options: list[str]
    ):
        self.__id = id
        self.__text = text
        self.__options = options
        self.__answer = None

    @property
    def id(self) -> int:
        return self.__id

    @property
    def text(self) -> str:
        return self.__text

    @property
    def options(self) -> list[str]:
        return self.__options.copy()

    @property
    def answer(self) -> str | None:
        return self.__answer

    def set_answer(self, answer: str):
        if answer not in self.__options:
            raise ValueError("Invalid answer")

        self.__answer = answer