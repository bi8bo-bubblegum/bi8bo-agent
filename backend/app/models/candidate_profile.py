import uuid

from datetime import datetime
from sqlalchemy import String, Text, DateTime, Integer, DECIMAL, Uuid, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from pgvector.sqlalchemy import Vector

from app.database import Base

# CandidateProfile 模型：候选人画像表
# 存储简历解析后的结构化数据和向量表示，是面试系统的核心数据
class CandidateProfile(Base):
    __tablename__ = "candidate_profiles"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, unique=True, index=True)
    resume_text: Mapped[str] = mapped_column(Text, nullable=False)
    parsed_data: Mapped[dict] = mapped_column(JSONB, nullable=False)
    profile_vector = mapped_column(Vector(1536), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

# ProfileEvolution 模型：画像演化记录表
# 记录候选人画像每次变更的增量数据（diff），实现"记忆演化"机制
# 设计思路：不是覆盖旧画像，而是记录每次变化的差异，可以回溯画像的完整演变历史
class ProfileEvolution(Base):
    __tablename__ = "profile_evolution"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    profile_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    diff_data: Mapped[dict] = mapped_column(JSONB, nullable=False)
    source_interview_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

# ProfileGraphEdge 模型：画像知识图谱的边表
# 用图结构表示候选人画像中各实体之间的关系
# 设计思路：将画像建模为知识图谱，节点是实体（技能、项目、候选人等），边是关系
#   例如：(候选人:张三) --[has_skill]--> (技能:Python)
#   图结构比扁平 JSON 更灵活，支持复杂的关系查询和推理
class ProfileGraphEdge(Base):
    __tablename__ = "profile_graph_edges"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    profile_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False, index=True)
    source_node: Mapped[str] = mapped_column(String(100), nullable=False)
    target_node: Mapped[str] = mapped_column(String(100), nullable=False)
    relation: Mapped[str] = mapped_column(String(100), nullable=False)
    wight: Mapped[float] = mapped_column(DECIMAL(3,2), nullable=False, default=1.0)
    evidence: Mapped[str] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

