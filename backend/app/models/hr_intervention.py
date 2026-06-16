import uuid

from datetime import datetime
from sqlalchemy import DateTime, Enum as SAEnum, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


# HRIntervention 模型：HR 介入记录表
# 记录 HR 在面试过程中的所有介入操作，实现"HR-AI 协同决策"
# 设计思路：HR 不是旁观者，可以实时介入面试过程，调整问题、暂停面试、覆盖评估等
#   每次介入都记录在案，便于审计和回溯
class HRIntervention(Base):
    __tablename__ = "hr_interventions"

    # id: 主键
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    interview_id: Mapped[uuid.UUID] = mapped_column(nullable=False, index=True)
    hr_id: Mapped[uuid.UUID] = mapped_column(nullable=False)
    type: Mapped[str] = mapped_column(
        SAEnum(
            "adjust_question", "override_eval", "pause", "resume", "add_note", name="intervention_type"
        ),
        nullable=False,
    )
    content: Mapped[dict] = mapped_column(JSONB, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())