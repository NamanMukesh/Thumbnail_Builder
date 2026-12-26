from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

def _uuid() -> str:
    return str(uuid4())

def _now() -> datetime:
    return datetime.now(timezone.utc)

class Base(DeclarativeBase):
    pass


class Thumbnail(Base):
    __tablename__ = "thumbnail"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    job_id: Mapped[str] = mapped_column(ForeignKey("job.id"), nullable=False)
    style_name: Mapped[str | None] = mapped_column(String, default=None)
    status: Mapped[str] = mapped_column(String, default="pending")
    error_message: Mapped[str | None] = mapped_column(String, default=None)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_now, nullable=False
    )
    job: Mapped["Job"] = relationship(back_populates="thumbnails")

class Job(Base):
    __tablename__ = "job"
    __table_args__ = (
        CheckConstraint(
            "num_thumbnails >= 1 AND num_thumbnails <= 3",
            name="check_job_num_thumbnails_range",
        ),
    )

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    prompt: Mapped[str] = mapped_column(String, nullable=False, default="")
    num_thumbnails: Mapped[int] = mapped_column(nullable=False, default=1)
    headshort_url: Mapped[str] = mapped_column(String, nullable=False, default="")
    status: Mapped[str] = mapped_column(String, default="pending")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_now, nullable=False
    )
    thumbnails: Mapped[list["Thumbnail"]] = relationship(back_populates="job")
