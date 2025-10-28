from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_post_categories(db: Session):

    query = db.query(models.PostCategories)

    post_categories_all = query.all()
    post_categories_all = (
        [new_data.to_dict() for new_data in post_categories_all]
        if post_categories_all
        else post_categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_all": post_categories_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    is_admin: int = raw_data.is_admin
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "status": status,
        "is_admin": is_admin,
        "username": username,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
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


async def get_inquiries(db: Session):

    query = db.query(models.Inquiries)

    inquiries_all = query.all()
    inquiries_all = (
        [new_data.to_dict() for new_data in inquiries_all]
        if inquiries_all
        else inquiries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_all": inquiries_all},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    created_by_user_id: int = raw_data.created_by_user_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    description: str = raw_data.description
    technologies_used: str = raw_data.technologies_used
    project_url: str = raw_data.project_url
    github_url: str = raw_data.github_url
    cover_image_url: str = raw_data.cover_image_url
    status: str = raw_data.status
    is_featured: int = raw_data.is_featured
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "slug": slug,
        "title": title,
        "status": status,
        "created_at": created_at,
        "github_url": github_url,
        "updated_at": updated_at,
        "description": description,
        "is_featured": is_featured,
        "project_url": project_url,
        "cover_image_url": cover_image_url,
        "technologies_used": technologies_used,
        "created_by_user_id": created_by_user_id,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def get_posts(db: Session):

    query = db.query(models.Posts)

    posts_all = query.all()
    posts_all = (
        [new_data.to_dict() for new_data in posts_all] if posts_all else posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_all": posts_all},
    }
    return res


async def get_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    posts_one = query.first()

    posts_one = (
        (posts_one.to_dict() if hasattr(posts_one, "to_dict") else vars(posts_one))
        if posts_one
        else posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_one": posts_one},
    }
    return res


async def post_posts(db: Session, raw_data: schemas.PostPosts):
    author_id: int = raw_data.author_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    content: str = raw_data.content
    excerpt: str = raw_data.excerpt
    status: str = raw_data.status
    is_featured: int = raw_data.is_featured
    view_count: int = raw_data.view_count
    published_at: str = raw_data.published_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "slug": slug,
        "title": title,
        "status": status,
        "content": content,
        "excerpt": excerpt,
        "author_id": author_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "view_count": view_count,
        "is_featured": is_featured,
        "published_at": published_at,
    }
    new_posts = models.Posts(**record_to_be_added)
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    posts_inserted_record = new_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_inserted_record": posts_inserted_record},
    }
    return res


async def delete_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        posts_deleted = record_to_delete.to_dict()
    else:
        posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_deleted": posts_deleted},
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


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    is_admin: int = raw_data.is_admin
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "is_admin": is_admin,
            "username": username,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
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


async def get_inquiries_id(db: Session, id: int):

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))

    inquiries_one = query.first()

    inquiries_one = (
        (
            inquiries_one.to_dict()
            if hasattr(inquiries_one, "to_dict")
            else vars(inquiries_one)
        )
        if inquiries_one
        else inquiries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_one": inquiries_one},
    }
    return res


async def post_inquiries(db: Session, raw_data: schemas.PostInquiries):
    client_name: str = raw_data.client_name
    client_email: str = raw_data.client_email
    client_phone: str = raw_data.client_phone
    subject: str = raw_data.subject
    message: str = raw_data.message
    status: str = raw_data.status
    is_read: int = raw_data.is_read
    received_at: str = raw_data.received_at
    resolved_by_user_id: int = raw_data.resolved_by_user_id

    record_to_be_added = {
        "status": status,
        "is_read": is_read,
        "message": message,
        "subject": subject,
        "client_name": client_name,
        "received_at": received_at,
        "client_email": client_email,
        "client_phone": client_phone,
        "resolved_by_user_id": resolved_by_user_id,
    }
    new_inquiries = models.Inquiries(**record_to_be_added)
    db.add(new_inquiries)
    db.commit()
    db.refresh(new_inquiries)
    inquiries_inserted_record = new_inquiries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_inserted_record": inquiries_inserted_record},
    }
    return res


async def delete_inquiries_id(db: Session, id: int):

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inquiries_deleted = record_to_delete.to_dict()
    else:
        inquiries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_deleted": inquiries_deleted},
    }
    return res


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "created_at": created_at,
        "description": description,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()
        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def post_post_categories(db: Session, raw_data: schemas.PostPostCategories):
    post_id: int = raw_data.post_id
    category_id: int = raw_data.category_id

    record_to_be_added = {"post_id": post_id, "category_id": category_id}
    new_post_categories = models.PostCategories(**record_to_be_added)
    db.add(new_post_categories)
    db.commit()
    db.refresh(new_post_categories)
    post_categories_inserted_record = new_post_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_inserted_record": post_categories_inserted_record},
    }
    return res


async def delete_post_categories_post_id(db: Session, post_id: int):

    query = db.query(models.PostCategories)
    query = query.filter(and_(models.PostCategories.post_id == post_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        post_categories_deleted = record_to_delete.to_dict()
    else:
        post_categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_deleted": post_categories_deleted},
    }
    return res


async def put_posts_id(db: Session, raw_data: schemas.PutPostsId):
    id: int = raw_data.id
    author_id: int = raw_data.author_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    content: str = raw_data.content
    excerpt: str = raw_data.excerpt
    status: str = raw_data.status
    is_featured: int = raw_data.is_featured
    view_count: int = raw_data.view_count
    published_at: str = raw_data.published_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))
    posts_edited_record = query.first()

    if posts_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "title": title,
            "status": status,
            "content": content,
            "excerpt": excerpt,
            "author_id": author_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "view_count": view_count,
            "is_featured": is_featured,
            "published_at": published_at,
        }.items():
            setattr(posts_edited_record, key, value)

        db.commit()
        db.refresh(posts_edited_record)

        posts_edited_record = (
            posts_edited_record.to_dict()
            if hasattr(posts_edited_record, "to_dict")
            else vars(posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_edited_record": posts_edited_record},
    }
    return res


async def get_post_categories_post_id(db: Session, post_id: int):

    query = db.query(models.PostCategories)
    query = query.filter(and_(models.PostCategories.post_id == post_id))

    post_categories_one = query.first()

    post_categories_one = (
        (
            post_categories_one.to_dict()
            if hasattr(post_categories_one, "to_dict")
            else vars(post_categories_one)
        )
        if post_categories_one
        else post_categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_one": post_categories_one},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    created_by_user_id: int = raw_data.created_by_user_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    description: str = raw_data.description
    technologies_used: str = raw_data.technologies_used
    project_url: str = raw_data.project_url
    github_url: str = raw_data.github_url
    cover_image_url: str = raw_data.cover_image_url
    status: str = raw_data.status
    is_featured: int = raw_data.is_featured
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "title": title,
            "status": status,
            "created_at": created_at,
            "github_url": github_url,
            "updated_at": updated_at,
            "description": description,
            "is_featured": is_featured,
            "project_url": project_url,
            "cover_image_url": cover_image_url,
            "technologies_used": technologies_used,
            "created_by_user_id": created_by_user_id,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def put_inquiries_id(db: Session, raw_data: schemas.PutInquiriesId):
    id: int = raw_data.id
    client_name: str = raw_data.client_name
    client_email: str = raw_data.client_email
    client_phone: str = raw_data.client_phone
    subject: str = raw_data.subject
    message: str = raw_data.message
    status: str = raw_data.status
    is_read: int = raw_data.is_read
    received_at: str = raw_data.received_at
    resolved_by_user_id: int = raw_data.resolved_by_user_id

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))
    inquiries_edited_record = query.first()

    if inquiries_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "is_read": is_read,
            "message": message,
            "subject": subject,
            "client_name": client_name,
            "received_at": received_at,
            "client_email": client_email,
            "client_phone": client_phone,
            "resolved_by_user_id": resolved_by_user_id,
        }.items():
            setattr(inquiries_edited_record, key, value)

        db.commit()
        db.refresh(inquiries_edited_record)

        inquiries_edited_record = (
            inquiries_edited_record.to_dict()
            if hasattr(inquiries_edited_record, "to_dict")
            else vars(inquiries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_edited_record": inquiries_edited_record},
    }
    return res


async def put_post_categories_post_id(
    db: Session, raw_data: schemas.PutPostCategoriesPostId
):
    post_id: int = raw_data.post_id
    category_id: int = raw_data.category_id

    query = db.query(models.PostCategories)
    query = query.filter(and_(models.PostCategories.post_id == post_id))
    post_categories_edited_record = query.first()

    if post_categories_edited_record:
        for key, value in {"post_id": post_id, "category_id": category_id}.items():
            setattr(post_categories_edited_record, key, value)

        db.commit()
        db.refresh(post_categories_edited_record)

        post_categories_edited_record = (
            post_categories_edited_record.to_dict()
            if hasattr(post_categories_edited_record, "to_dict")
            else vars(post_categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_categories_edited_record": post_categories_edited_record},
    }
    return res
