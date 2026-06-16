import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.candidate_profile import CandidateProfile, ProfileEvolution, ProfileGraphEdge
from app.models.evaluation import Evaluation
from app.models.interview import Interview, Message

class LongTermMemory:

    @staticmethod
    async def get_profile(db: AsyncSession, user_id: uuid.UUID) -> CandidateProfile | None:
        result = await db.execute(
            select(CandidateProfile).where(CandidateProfile.user_id == user_id)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_profile_evolution(db: AsyncSession, profile_id: uuid.UUID) -> list[ProfileEvolution]:
        result = await db.execute(
            select(ProfileEvolution)
            .where(ProfileEvolution.profile_id == profile_id)
            .order_by(ProfileEvolution.version)
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_profile_graph(db: AsyncSession, profile_id: uuid.UUID) -> list[ProfileGraphEdge]:
        result = await db.execute(
            select(ProfileGraphEdge)
            .where(ProfileGraphEdge.profile_id == profile_id)
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_interview_messages(db: AsyncSession, interview_id: uuid.UUID) -> list[Message]:
        result = await db.execute(
            select(Message)
            .where(Message.interview_id == interview_id)
            .order_by(Message.created_at)
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_evalution(db: AsyncSession, interview_id: uuid.UUID) -> Evaluation | None:
        result = await db.execute(
            select(Evaluation)
            .where(Evaluation.interview_id == interview_id)
        )
        return result.scalar_one_or_none()