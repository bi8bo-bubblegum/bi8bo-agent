import uuid

from datetime import datetime
from sqlalchemy import Text, DateTime, DECIMAL, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database import Base

# Evaluation 模型：评估报告表
# 存储面试结束后 AI 评估 Agent 生成的多维度评估报告
# 设计思路：一次面试对应一份评估报告（一对一关系），由 AI 生成，HR 可审核修改
class Evaluation(Base):
    __tablename__ = "evaluations"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    interview_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, unique=True, index=True)
    overall_score: Mapped[float] = mapped_column(DECIMAL(3,1), nullable=False)
    dimensions: Mapped[dict] = mapped_column(JSONB, nullable=False)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    suggestions: Mapped[dict] = mapped_column(JSONB, nullable=True)
    hr_review: Mapped[dict] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())