import uuid

from datetime import datetime
from sqlalchemy import String, Text, Uuid, DateTime, Integer, Enum as SAEnum
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

# Interview 模型：面试表
# 记录一次完整的面试会话，从创建到完成的全生命周期
class Interview(Base):
    __tablename__ = "interviews"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    candidate_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    hr_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=True)
    position: Mapped[str] = mapped_column(String(100), nullable=False)
    job_requirements: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[str] = mapped_column(
        SAEnum("created", "running", "paused", "completed", name="interview_status"),
        default="created"
    )
    current_round: Mapped[int] = mapped_column(Integer, default=0)
    strategy: Mapped[dict] = mapped_column(JSONB, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    completed_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)

# InterviewRound 模型：面试轮次表
# 一次面试包含多个轮次，每轮聚焦不同的考察维度
# 设计思路：将面试拆分为多轮，每轮有独立的策略和状态，便于灵活控制面试流程
class InterviewRound(Base):
    __tablename__ = "interview_rounds"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.UUID)
    interview_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    round_num: Mapped[int] = mapped_column(Integer, nullable=False)
    focus_area: Mapped[str] = mapped_column(
        SAEnum("skill_deep_dive", "behavioral", "project_review", "culture_fit", name="focus_area"),
        nullable=False
    )
    question_strategy: Mapped[dict] = mapped_column(JSONB, nullable=False)
    status: Mapped[str] = mapped_column(
        SAEnum("pending", "running", "completed", name="round_status"), default="pending"
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

# Message 模型：消息表
# 存储面试过程中的所有对话消息，包括 AI 提问、候选人回答、HR 介入、系统提示等
class Message(Base):
    __tablename__ = "messages"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    interview_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    round_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    role: Mapped[str] = mapped_column(
        SAEnum("ai", "candidate", "hr", "system", name="message_role"),
        nullable=False
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)
    metadata_: Mapped[dict] = mapped_column(JSONB, name="metadata", nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
