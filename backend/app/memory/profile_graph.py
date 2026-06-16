import uuid

from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import ProfileGraphEdge


class ProfileGraph:

    @staticmethod
    async def add_edge(
            db: AsyncSession,
            profile_id: uuid.UUID,
            source_node: str,
            target_node: str,
            relation: str,
            weight: float = 1.0,
            evidence: str = None
    ) -> ProfileGraphEdge:
        edge = ProfileGraphEdge(
            id=uuid.uuid4(),
            profile_id=profile_id,
            source_node=source_node,
            target_node=target_node,
            relation=relation,
            weight=weight,
            evidence=evidence
        )
        db.add(edge)
        await db.flush()
        return edge

    @staticmethod
    async def add_edges_batch(db: AsyncSession, profile_id: uuid.UUID, edges: list[dict]) -> list[ProfileGraphEdge]:
        results = []
        for e in edges:
            edge = await ProfileGraph.add_edge(
                db,
                profile_id=profile_id,
                source_node=e["source_node"],  # 必填字段，用 [] 访问
                target_node=e["target_node"],  # 必填字段
                relation=e["relation"],  # 必填字段
                weight=e.get("weight", 1.0),  # 可选字段，默认 1.0
                evidence=e.get("evidence"),  # 可选字段，默认 None
            )
            results.append(edge)
        return results

    @staticmethod
    async def get_related_nodes(db: AsyncSession, profile_id: uuid.UUID, node: str) -> list[dict]:
        result = await db.execute(
            select(ProfileGraphEdge)
            .where(ProfileGraphEdge.profile_id == profile_id,
                   or_(ProfileGraphEdge.source_node == node, ProfileGraphEdge.target_node == node)
                   )
        )
        edges = list(result.scalars().all())
        related = []
        for edge in edges:
            if edge.source_node == node:
                related.append(
                    {
                        "node": edge.target_node,
                        "relation": edge.relation,
                        "weight": edge.weight,
                    }
                )
            else:
                related.append(
                    {
                        "node": edge.source_node,
                        "relation": f"reverse_{edge.relation}",
                        "weight": edge.weight,
                    }
                )
        return related