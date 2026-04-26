"""
路由 - /api/bamboo  竹子模板专属分析接口
"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional

from models.bamboo_pattern import bamboo_analyzer

router = APIRouter()


class GeoEvent(BaseModel):
    region: str
    type: str      # military / economic / diplomatic
    intensity: int  # 1-10


class BambooAnalysisRequest(BaseModel):
    stock_code: str
    prices: List[float]
    volumes: List[float]
    news_count: Optional[int] = 5
    announcement_count: Optional[int] = 2
    sentiment_score: Optional[float] = 0.0
    geo_events: Optional[List[GeoEvent]] = []


@router.post("/api/bamboo/analyze")
async def bamboo_analyze(req: BambooAnalysisRequest):
    """完整竹子模板分析"""
    geo_events_dict = [e.dict() for e in (req.geo_events or [])]
    result = bamboo_analyzer.full_analysis(
        stock_code=req.stock_code,
        prices=req.prices,
        volumes=req.volumes,
        news_count=req.news_count,
        announcement_count=req.announcement_count,
        sentiment_score=req.sentiment_score,
        geo_events=geo_events_dict,
    )
    return result


@router.post("/api/bamboo/nodes")
async def identify_nodes(req: BambooAnalysisRequest):
    """仅识别竹节位置"""
    nodes = bamboo_analyzer.identify_nodes(req.prices, req.volumes)
    current = bamboo_analyzer.get_current_node(nodes)
    return {
        "nodes_count": len(nodes),
        "current_node": current,
        "all_nodes": nodes[-10:],  # 只返回最近10个
    }


@router.post("/api/bamboo/geo-risk")
async def geo_risk(events: List[GeoEvent]):
    """地缘政治风险评估"""
    geo_events_dict = [e.dict() for e in events]
    return bamboo_analyzer.calc_geopolitical_risk(geo_events_dict)
