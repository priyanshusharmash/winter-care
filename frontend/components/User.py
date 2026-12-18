from enum import Enum

class UserType(Enum):
    Guardian='Guardian'
    CareRecipient='CareRecipient'

class User:
    def __init__(self,name,type:UserType):
        self.__name=name
        self.__type=type

    @property
    def name(self)->str:
        return self.__name

    @property
    def type(self) -> UserType:
        return self.__type