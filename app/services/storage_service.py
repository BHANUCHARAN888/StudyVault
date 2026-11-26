from functools import lru_cache

import shutil
from pathlib import Path

import boto3
from botocore.config import Config

from app.core.config import settings


@lru_cache
def get_s3_client():
    if not all(
        [
            settings.b2_key_id,
            settings.b2_application_key,
            settings.b2_bucket_name,
            settings.b2_endpoint_url,
        ]
    ):
        raise RuntimeError("Backblaze B2 configuration is incomplete")

    return boto3.client(
        "s3",
        endpoint_url=settings.b2_endpoint_url,
        aws_access_key_id=settings.b2_key_id,
        aws_secret_access_key=(
            settings.b2_application_key.get_secret_value()
        ),
        config=Config(
            signature_version="s3v4",
        ),
        region_name=settings.b2_region,
    )


def upload_file(
    file_object,
    object_key: str,
    content_type: str = "application/pdf",
) -> str:
    if settings.app_env == "development":
        relative_path = Path(object_key)

        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ValueError("Invalid storage path")

        destination = (settings.storage_dir / relative_path).resolve()
        storage_root = settings.storage_dir.resolve()

        if not destination.is_relative_to(storage_root):
            raise ValueError("Invalid storage path")

        destination.parent.mkdir(parents=True, exist_ok=True)

        file_object.seek(0)

        with destination.open("wb") as destination_file:
            shutil.copyfileobj(file_object, destination_file)

        return str(destination)

    client = get_s3_client()

    client.upload_fileobj(
        file_object,
        settings.b2_bucket_name,
        object_key,
        ExtraArgs={"ContentType": content_type},
    )

    return object_key


def download_file(file_path: str):
    path = Path(file_path)

    if path.is_absolute():
        storage_root = settings.storage_dir.resolve()
        resolved_path = path.resolve()

        if not resolved_path.is_relative_to(storage_root):
            raise ValueError("Invalid local storage path")

        if not resolved_path.is_file():
            raise FileNotFoundError("PDF file not found")

        return resolved_path.open("rb")

    client = get_s3_client()

    response = client.get_object(
        Bucket=settings.b2_bucket_name,
        Key=file_path,
    )

    return response["Body"]


def delete_file(file_path: str) -> None:
    path = Path(file_path)

    if path.is_absolute():
        storage_root = settings.storage_dir.resolve()
        resolved_path = path.resolve()

        if not resolved_path.is_relative_to(storage_root):
            raise ValueError("Invalid local storage path")

        if resolved_path.exists():
            resolved_path.unlink()

        return

    client = get_s3_client()

    client.delete_object(
        Bucket=settings.b2_bucket_name,
        Key=file_path,
    )
