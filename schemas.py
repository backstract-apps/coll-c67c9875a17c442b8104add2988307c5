from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    created_at: datetime.time
    username: str


class ReadUsers(BaseModel):
    created_at: datetime.time
    username: str
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    created_at: Optional[Any]=None
    username: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    created_at: Optional[Any]=None
    username: Optional[str]=None

    class Config:
        from_attributes = True

