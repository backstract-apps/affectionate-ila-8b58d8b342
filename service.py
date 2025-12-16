from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def put_analytics_events_id(db: Session, raw_data: schemas.PutAnalyticsEventsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    event_type: str = raw_data.event_type
    event_data: str = raw_data.event_data
    timestamp_dt: str = convert_to_datetime(raw_data.timestamp_dt)

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))
    analytics_events_edited_record = query.first()

    if analytics_events_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "event_data": event_data,
            "event_type": event_type,
            "timestamp_dt": timestamp_dt,
        }.items():
            setattr(analytics_events_edited_record, key, value)

        db.commit()
        db.refresh(analytics_events_edited_record)

        analytics_events_edited_record = (
            analytics_events_edited_record.to_dict()
            if hasattr(analytics_events_edited_record, "to_dict")
            else vars(analytics_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_edited_record": analytics_events_edited_record},
    }
    return res


async def delete_sessions_id(db: Session, id: int):

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sessions_deleted = record_to_delete.to_dict()
    else:
        sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_deleted": sessions_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_analytics_events(db: Session):

    query = db.query(models.AnalyticsEvents)

    analytics_events_all = query.all()
    analytics_events_all = (
        [new_data.to_dict() for new_data in analytics_events_all]
        if analytics_events_all
        else analytics_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_all": analytics_events_all},
    }
    return res


async def get_sessions(db: Session):

    query = db.query(models.Sessions)

    sessions_all = query.all()
    sessions_all = (
        [new_data.to_dict() for new_data in sessions_all]
        if sessions_all
        else sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_all": sessions_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_sessions_id(db: Session, id: int):

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))

    sessions_one = query.first()

    sessions_one = (
        (
            sessions_one.to_dict()
            if hasattr(sessions_one, "to_dict")
            else vars(sessions_one)
        )
        if sessions_one
        else sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_one": sessions_one},
    }
    return res


async def get_analytics_events_id(db: Session, id: int):

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))

    analytics_events_one = query.first()

    analytics_events_one = (
        (
            analytics_events_one.to_dict()
            if hasattr(analytics_events_one, "to_dict")
            else vars(analytics_events_one)
        )
        if analytics_events_one
        else analytics_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_one": analytics_events_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    subscription_status: str = raw_data.subscription_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "subscription_status": subscription_status,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_analytics_events(db: Session, raw_data: schemas.PostAnalyticsEvents):
    user_id: int = raw_data.user_id
    event_type: str = raw_data.event_type
    event_data: str = raw_data.event_data
    timestamp_dt: str = convert_to_datetime(raw_data.timestamp_dt)

    record_to_be_added = {
        "user_id": user_id,
        "event_data": event_data,
        "event_type": event_type,
        "timestamp_dt": timestamp_dt,
    }
    new_analytics_events = models.AnalyticsEvents(**record_to_be_added)
    db.add(new_analytics_events)
    db.commit()
    db.refresh(new_analytics_events)
    analytics_events_inserted_record = new_analytics_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_inserted_record": analytics_events_inserted_record},
    }
    return res


async def post_sessions(db: Session, raw_data: schemas.PostSessions):
    user_id: int = raw_data.user_id
    login_time_dt: str = convert_to_datetime(raw_data.login_time_dt)
    logout_time_dt: str = convert_to_datetime(raw_data.logout_time_dt)
    ip_address: str = raw_data.ip_address

    record_to_be_added = {
        "user_id": user_id,
        "ip_address": ip_address,
        "login_time_dt": login_time_dt,
        "logout_time_dt": logout_time_dt,
    }
    new_sessions = models.Sessions(**record_to_be_added)
    db.add(new_sessions)
    db.commit()
    db.refresh(new_sessions)
    sessions_inserted_record = new_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_inserted_record": sessions_inserted_record},
    }
    return res


async def put_sessions_id(db: Session, raw_data: schemas.PutSessionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    login_time_dt: str = convert_to_datetime(raw_data.login_time_dt)
    logout_time_dt: str = convert_to_datetime(raw_data.logout_time_dt)
    ip_address: str = raw_data.ip_address

    query = db.query(models.Sessions)
    query = query.filter(and_(models.Sessions.id == id))
    sessions_edited_record = query.first()

    if sessions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "ip_address": ip_address,
            "login_time_dt": login_time_dt,
            "logout_time_dt": logout_time_dt,
        }.items():
            setattr(sessions_edited_record, key, value)

        db.commit()
        db.refresh(sessions_edited_record)

        sessions_edited_record = (
            sessions_edited_record.to_dict()
            if hasattr(sessions_edited_record, "to_dict")
            else vars(sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sessions_edited_record": sessions_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    subscription_status: str = raw_data.subscription_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "subscription_status": subscription_status,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_analytics_events_id(db: Session, id: int):

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analytics_events_deleted = record_to_delete.to_dict()
    else:
        analytics_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_deleted": analytics_events_deleted},
    }
    return res
