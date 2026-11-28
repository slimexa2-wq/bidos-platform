# bidos-platform 架构说明

## 核心分层 (`apps/api/app/`)
- `core/config.py`：全量 `BIDOS_*` 环境变量唯一配置权威源。
- `utils/datetime_utils.py`：时区归一化 `as_aware()` 唯一权威实现。
- `domain.py`：核心领域模型。
- `repositories/`：数据持久化（`postgres_repository.py`、`memory_repository.py`）。
- `services/`：招投标分析、证据聚合、标书核验、调度等核心业务服务。
- `routes/` & `main.py`：FastAPI HTTP 路由装配与生命周期。
- `ultra_modules/`：扩展能力库与统一入口 `hub.py`。
