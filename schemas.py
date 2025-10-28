from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: str
    email: str
    password_hash: str
    full_name: Optional[str]=None
    is_admin: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password_hash: str
    full_name: Optional[str]=None
    is_admin: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Inquiries(BaseModel):
    client_name: str
    client_email: str
    client_phone: Optional[str]=None
    subject: Optional[str]=None
    message: str
    status: Optional[str]=None
    is_read: Optional[int]=None
    received_at: Optional[Any]=None
    resolved_by_user_id: Optional[int]=None


class ReadInquiries(BaseModel):
    client_name: str
    client_email: str
    client_phone: Optional[str]=None
    subject: Optional[str]=None
    message: str
    status: Optional[str]=None
    is_read: Optional[int]=None
    received_at: Optional[Any]=None
    resolved_by_user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    created_by_user_id: int
    title: str
    slug: str
    description: str
    technologies_used: Optional[str]=None
    project_url: Optional[str]=None
    github_url: Optional[str]=None
    cover_image_url: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    created_by_user_id: int
    title: str
    slug: str
    description: str
    technologies_used: Optional[str]=None
    project_url: Optional[str]=None
    github_url: Optional[str]=None
    cover_image_url: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Posts(BaseModel):
    author_id: int
    title: str
    slug: str
    content: str
    excerpt: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    view_count: Optional[int]=None
    published_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadPosts(BaseModel):
    author_id: int
    title: str
    slug: str
    content: str
    excerpt: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    view_count: Optional[int]=None
    published_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: str
    slug: str
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    slug: str
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PostCategories(BaseModel):
    post_id: int
    category_id: int


class ReadPostCategories(BaseModel):
    post_id: int
    category_id: int
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_admin: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    created_by_user_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    technologies_used: Optional[str]=None
    project_url: Optional[str]=None
    github_url: Optional[str]=None
    cover_image_url: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPosts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content: Optional[str]=None
    excerpt: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    view_count: Optional[int]=None
    published_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_admin: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInquiries(BaseModel):
    client_name: Optional[str]=None
    client_email: Optional[str]=None
    client_phone: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    status: Optional[str]=None
    is_read: Optional[int]=None
    received_at: Optional[str]=None
    resolved_by_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPostCategories(BaseModel):
    post_id: Optional[int]=None
    category_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutPostsId(BaseModel):
    id: Optional[int]=None
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content: Optional[str]=None
    excerpt: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    view_count: Optional[int]=None
    published_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Optional[int]=None
    created_by_user_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    technologies_used: Optional[str]=None
    project_url: Optional[str]=None
    github_url: Optional[str]=None
    cover_image_url: Optional[str]=None
    status: Optional[str]=None
    is_featured: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInquiriesId(BaseModel):
    id: Optional[int]=None
    client_name: Optional[str]=None
    client_email: Optional[str]=None
    client_phone: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    status: Optional[str]=None
    is_read: Optional[int]=None
    received_at: Optional[str]=None
    resolved_by_user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutPostCategoriesPostId(BaseModel):
    post_id: Optional[int]=None
    category_id: Optional[int]=None

    class Config:
        from_attributes = True

