"""
竹子模板核心算法 - 7533竹子股票助手
股市如竹林，涨跌有节律。识得竹节位，投资自有据。
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class BambooPatternAnalyzer:
    """竹子模板分析器 - 识别市场竹节位置，生成交易信号"""

    def __init__(self):
        # 竹子模板核心参数
        self.params = {
            "node_distance_base": 20,   # 基础竹节间距（交易日）
            "growth_rate_base": 0.05,   # 基础生长率
            "leaf_density_weight": 0.30,  # 竹叶信息密度权重
            "root_strength_weight": 0.40, # 竹根基本面权重
            "space_resonance_weight": 0.30, # 空间共振权重
        }

    # ─── 竹节识别 ─────────────────────────────────────────────────

    def identify_nodes(self, prices: list, volumes: list, time_window: int = 60) -> list:
        """
        识别竹节位置
        
        参数:
            prices:  收盘价列表（由近到远排列）
            volumes: 成交量列表
            time_window: 回望窗口（交易日）

        返回:
            nodes: [{"type", "strength", "confidence", "price", "index"}]
        """
        if len(prices) < time_window:
            return []

        prices_s  = pd.Series(prices)
        volumes_s = pd.Series(volumes)

        ma20  = prices_s.rolling(20).mean()
        ma60  = prices_s.rolling(60).mean()
        rsi   = self._calc_rsi(prices_s, 14)
        macd, signal = self._calc_macd(prices_s)
        avg_vol = volumes_s.rolling(time_window).mean()

        nodes = []
        for i in range(time_window, len(prices)):
            if any(pd.isna([ma20.iloc[i], ma60.iloc[i], rsi.iloc[i]])):
                continue

            p     = prices[i]
            vol   = volumes[i]
            avol  = avg_vol.iloc[i] if not pd.isna(avg_vol.iloc[i]) else vol

            # 底部节
            if (ma20.iloc[i] > ma60.iloc[i]
                    and rsi.iloc[i] < 30
                    and vol > avol * 1.2):
                nodes.append({"index": i, "type": "bottom_node",
                               "strength": 0.85, "confidence": 0.90, "price": p})

            # 上升节
            elif (ma20.iloc[i] > ma60.iloc[i]
                  and 50 <= rsi.iloc[i] <= 80
                  and not pd.isna(macd.iloc[i])
                  and macd.iloc[i] > signal.iloc[i]):
                nodes.append({"index": i, "type": "rising_node",
                               "strength": 0.65, "confidence": 0.75, "price": p})

            # 顶部节
            elif (ma20.iloc[i] < ma60.iloc[i]
                  and rsi.iloc[i] > 70
                  and vol > avol * 1.5):
                nodes.append({"index": i, "type": "top_node",
                               "strength": 0.70, "confidence": 0.80, "price": p})

            # 下降节
            elif (ma20.iloc[i] < ma60.iloc[i]
                  and rsi.iloc[i] < 50
                  and not pd.isna(macd.iloc[i])
                  and macd.iloc[i] < signal.iloc[i]):
                nodes.append({"index": i, "type": "falling_node",
                               "strength": 0.55, "confidence": 0.65, "price": p})

        return nodes

    def get_current_node(self, nodes: list) -> Optional[dict]:
        """获取最近（最新）的竹节"""
        if not nodes:
            return None
        return max(nodes, key=lambda x: x["index"])

    # ─── 竹叶信息密度 ─────────────────────────────────────────────

    def calc_leaf_density(self, news_count: int, announcement_count: int,
                           sentiment_score: float) -> float:
        """
        计算竹叶信息密度（0-1）

        参数:
            news_count:         近期相关新闻数量
            announcement_count: 近期公告数量
            sentiment_score:    情绪得分（-1 到 1）

        返回:
            density: 信息密度（0-1）
        """
        # 新闻密度（超过10条视为高密度）
        news_density  = min(news_count / 10.0, 1.0)
        # 公告密度（超过5条视为高密度）
        ann_density   = min(announcement_count / 5.0, 1.0)
        # 情绪标准化到0-1
        sentiment_norm = (sentiment_score + 1) / 2.0

        density = 0.4 * news_density + 0.3 * ann_density + 0.3 * sentiment_norm
        return round(max(0.0, min(1.0, density)), 3)

    # ─── 地缘政治风险 ─────────────────────────────────────────────

    def calc_geopolitical_risk(self, events: list) -> dict:
        """
        计算地缘政治风险评分

        参数:
            events: [{"region": str, "type": str, "intensity": 1-10}]

        返回:
            {"risk_score": 0-100, "market_impact": 0-1, "level": str}
        """
        region_weights = {
            "taiwan_strait":    0.80,
            "us_china_trade":   0.75,
            "south_china_sea":  0.60,
            "russia_ukraine":   0.50,
            "middle_east":      0.40,
        }
        event_type_weights = {
            "military":    0.40,
            "economic":    0.35,
            "diplomatic":  0.25,
        }

        if not events:
            return {"risk_score": 10, "market_impact": 0.05, "level": "低风险"}

        total_score  = 0.0
        total_weight = 0.0
        for ev in events:
            rw = region_weights.get(ev.get("region", ""), 0.50)
            tw = event_type_weights.get(ev.get("type", ""), 0.33)
            intensity = max(1, min(10, ev.get("intensity", 5)))
            score  = intensity * 10 * rw * tw
            weight = rw * tw
            total_score  += score
            total_weight += weight

        risk_score = round(total_score / total_weight, 1) if total_weight > 0 else 10
        risk_score = max(0, min(100, risk_score))

        if risk_score >= 80:
            level = "极高风险";  market_impact = 0.80
        elif risk_score >= 60:
            level = "高风险";    market_impact = 0.60
        elif risk_score >= 40:
            level = "中等风险";  market_impact = 0.40
        elif risk_score >= 20:
            level = "低风险";    market_impact = 0.20
        else:
            level = "极低风险";  market_impact = 0.05

        return {"risk_score": risk_score, "market_impact": market_impact, "level": level}

    # ─── 交易信号生成 ─────────────────────────────────────────────

    def generate_signals(self, node: Optional[dict], leaf_density: float,
                          geo_risk: dict, growth_rate: float = 0.5) -> dict:
        """
        生成竹子模板交易信号

        参数:
            node:         当前竹节信息
            leaf_density: 竹叶信息密度（0-1）
            geo_risk:     地缘政治风险字典
            growth_rate:  竹子生长速率（0-1）

        返回:
            signal: {"action", "position_size", "stop_loss_ratio",
                     "reason", "node_type", "confidence"}
        """
        risk_score   = geo_risk.get("risk_score", 10)
        node_type    = node["type"] if node else "unknown"
        node_price   = node["price"] if node else 0.0
        confidence   = node["confidence"] if node else 0.5

        # 危险节：无论如何先避险
        if risk_score > 80:
            return {
                "action": "clear",
                "position_size": 0.05,
                "stop_loss_ratio": 0.05,
                "reason": f"地缘政治极高风险（{risk_score}分），清仓避险",
                "node_type": node_type,
                "confidence": 0.9,
            }

        # 按竹节类型决策
        if node_type == "bottom_node" and leaf_density > 0.5 and risk_score < 40:
            return {
                "action": "strong_buy",
                "position_size": 0.80,
                "stop_loss_ratio": 0.08,
                "reason": f"底部节确认（置信度{confidence:.0%}），叶密度{leaf_density:.2f}，风险{risk_score}分",
                "node_type": node_type,
                "confidence": confidence,
            }
        elif node_type == "rising_node" and growth_rate > 0.5 and risk_score < 50:
            return {
                "action": "buy",
                "position_size": 0.60,
                "stop_loss_ratio": 0.06,
                "reason": f"上升节，生长率{growth_rate:.2f}，风险{risk_score}分",
                "node_type": node_type,
                "confidence": confidence,
            }
        elif node_type in ("top_node",) or risk_score > 70:
            return {
                "action": "sell",
                "position_size": 0.25,
                "stop_loss_ratio": None,
                "reason": f"顶部节或高风险（{risk_score}分），减仓至25%",
                "node_type": node_type,
                "confidence": confidence,
            }
        elif node_type == "falling_node":
            return {
                "action": "light",
                "position_size": 0.20,
                "stop_loss_ratio": 0.05,
                "reason": f"下降节，轻仓观望，风险{risk_score}分",
                "node_type": node_type,
                "confidence": confidence,
            }
        else:
            return {
                "action": "hold",
                "position_size": 0.50,
                "stop_loss_ratio": 0.06,
                "reason": "竹节信号不明确，维持中性仓位",
                "node_type": node_type,
                "confidence": 0.5,
            }

    # ─── 综合分析报告 ─────────────────────────────────────────────

    def full_analysis(self, stock_code: str, prices: list, volumes: list,
                       news_count: int = 5, announcement_count: int = 2,
                       sentiment_score: float = 0.0, geo_events: list = None) -> dict:
        """
        完整竹子模板分析

        返回结构化分析报告
        """
        if geo_events is None:
            geo_events = []

        nodes         = self.identify_nodes(prices, volumes)
        current_node  = self.get_current_node(nodes)
        leaf_density  = self.calc_leaf_density(news_count, announcement_count, sentiment_score)
        geo_risk      = self.calc_geopolitical_risk(geo_events)
        signal        = self.generate_signals(current_node, leaf_density, geo_risk)

        # 竹子形态综合判断
        node_type = current_node["type"] if current_node else "unknown"
        node_cn   = {
            "bottom_node":  "底部节 - 蓄力待发",
            "rising_node":  "上升节 - 竹笋破土",
            "top_node":     "顶部节 - 竹冠摇曳",
            "falling_node": "下降节 - 竹叶飘落",
            "unknown":      "节位不明 - 静观其变",
        }.get(node_type, "节位不明")

        action_cn = {
            "strong_buy": "强烈买入",
            "buy":        "建仓买入",
            "hold":       "持仓观望",
            "light":      "轻仓待机",
            "sell":       "减仓卖出",
            "clear":      "清仓避险",
        }.get(signal["action"], "持仓观望")

        return {
            "stock_code":      stock_code,
            "timestamp":       datetime.now().strftime("%Y-%m-%d %H:%M"),
            "bamboo_form":     node_cn,
            "leaf_density":    leaf_density,
            "geo_risk":        geo_risk,
            "signal": {
                **signal,
                "action_cn": action_cn,
            },
            "nodes_count":     len(nodes),
            "summary": (
                f"【竹节定位】{node_cn}\n"
                f"【竹叶密度】{leaf_density:.2f}（信息活跃度）\n"
                f"【地缘风险】{geo_risk['risk_score']}分（{geo_risk['level']}）\n"
                f"【操作建议】{action_cn}，仓位{signal['position_size']:.0%}\n"
                f"【依据】{signal['reason']}"
            ),
        }

    # ─── 技术指标计算 ─────────────────────────────────────────────

    def _calc_rsi(self, prices: pd.Series, period: int = 14) -> pd.Series:
        delta = prices.diff()
        gain  = delta.clip(lower=0).rolling(period).mean()
        loss  = (-delta.clip(upper=0)).rolling(period).mean()
        rs    = gain / (loss + 1e-9)
        return 100 - 100 / (1 + rs)

    def _calc_macd(self, prices: pd.Series,
                   fast: int = 12, slow: int = 26, signal: int = 9):
        ema_fast   = prices.ewm(span=fast, adjust=False).mean()
        ema_slow   = prices.ewm(span=slow, adjust=False).mean()
        macd_line  = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=signal, adjust=False).mean()
        return macd_line, signal_line

    def _calc_ma(self, prices: pd.Series, window: int) -> pd.Series:
        return prices.rolling(window).mean()


# ─── 单例（供其他模块直接导入使用）─────────────────────────────────
bamboo_analyzer = BambooPatternAnalyzer()
