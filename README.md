# 7533 竹子股票助手

> 股市如竹林，涨跌有节律。识得竹节位，投资自有据。

## 项目简介

基于**竹子模板理论**的创新股票分析系统，融合：
- 🌿 生物学隐喻（竹子生长周期 → 市场周期）
- ⏰ 时空维度分析（长/中/短/超短期竹节理论）
- 🌍 地缘政治量化（将外部风险转化为可计算参数）
- 📚 岱岱思想融合（历史周期律与文明视角宏观判断）

## 快速启动

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动服务
python server.py

# 3. 访问
# 聊天页面: http://localhost:8005
# API文档:  http://localhost:8005/docs
```

## 目录结构

```
7533_bamboo_stock/
├── server.py               # FastAPI 主服务（端口 8005）
├── requirements.txt
├── core/
│   ├── config.py           # 配置读写
│   └── chat_engine.py      # 流式聊天引擎
├── models/
│   └── bamboo_pattern.py   # 竹子模板核心算法
├── routers/
│   ├── chat.py             # /api/chat 对话接口
│   ├── config.py           # /api/config 配置接口
│   └── bamboo.py           # /api/bamboo/* 专属分析接口
├── data/
│   ├── config.json         # 系统配置（API Key等）
│   └── system_prompt.md    # 竹子助手系统提示词
├── static/
│   └── index.html          # 竹林主题聊天界面
└── logs/                   # 运行日志
```

## 竹节体系

| 竹节类型 | 市场信号 | 建议仓位 |
|---------|---------|---------|
| 底部节 🔴 | RSI<30 + 放量 + 均线金叉趋势 | 70-90% |
| 上升节 🔴 | MACD多头 + RSI 50-80 | 50-70% |
| 顶部节 🟢 | RSI>70 + 异常放量 | 20-40% |
| 下降节 🟢 | MACD死叉 + 均线空头 | 10-30% |
| 危险节 ⚠️ | 地缘风险>70分 | 0-10%  |

> 注：按A股涨跌色彩惯例，红色=买入信号，绿色=卖出信号

## API 接口

```
POST /api/chat          - 流式对话（SSE）
GET  /api/config        - 读取配置
POST /api/config        - 更新配置
POST /api/bamboo/analyze  - 完整竹子模板分析
POST /api/bamboo/nodes    - 识别竹节位置
POST /api/bamboo/geo-risk - 地缘政治风险评估
GET  /health            - 健康检查
GET  /status            - 系统状态
```

## 免责声明

本系统仅供参考，不构成投资建议。股市有风险，投资需谨慎。
