from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    subscription_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    subscription_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    user_id: Optional[int]=None
    login_time_dt: Optional[Any]=None
    logout_time_dt: Optional[Any]=None
    ip_address: Optional[str]=None


class ReadSessions(BaseModel):
    user_id: Optional[int]=None
    login_time_dt: Optional[Any]=None
    logout_time_dt: Optional[Any]=None
    ip_address: Optional[str]=None
    class Config:
        from_attributes = True


class AnalyticsEvents(BaseModel):
    user_id: Optional[int]=None
    event_type: Optional[str]=None
    event_data: Optional[str]=None
    timestamp_dt: Optional[Any]=None


class ReadAnalyticsEvents(BaseModel):
    user_id: Optional[int]=None
    event_type: Optional[str]=None
    event_data: Optional[str]=None
    timestamp_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutAnalyticsEventsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    event_type: Optional[str]=None
    event_data: Optional[str]=None
    timestamp_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    subscription_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAnalyticsEvents(BaseModel):
    user_id: Optional[int]=None
    event_type: Optional[str]=None
    event_data: Optional[str]=None
    timestamp_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSessions(BaseModel):
    user_id: Optional[int]=None
    login_time_dt: Optional[str]=None
    logout_time_dt: Optional[str]=None
    ip_address: Optional[str]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    login_time_dt: Optional[str]=None
    logout_time_dt: Optional[str]=None
    ip_address: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    subscription_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnalyticsEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_analytics_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalyticsEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analytics_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
