from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadActivities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    currency: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadExpenses(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    currency: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TripCollaborators(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTripCollaborators(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTripCollaborators(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    currency: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    currency: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripCollaboratorsTripId(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    category: Optional[str]=None
    start_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for get_trip_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_trip_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
