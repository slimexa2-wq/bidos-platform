# bidos-platform 架构决策记录 (ADR)

## ADR-001: 消除嵌套重复目录与根目录一次性脚本
- **决策**：将误置于 `bidos-platform/bidos-platform/` 的 5 个 `ultra_modules` 与 5 个测试归位至根目录，更新 `ultra_modules/__init__.py`，删除嵌套目录及 16 个根目录临时补丁/推送脚本。

## ADR-002: 时间工具与配置 SSOT 收口
- **决策**：抽离 `apps/api/app/utils/datetime_utils.py:as_aware`，消除 `postgres_repository.py`、`search_sql.py`、`evidence_aggregator.py` 的 3 份重复 `_as_aware`；将散落的 `BIDOS_*` 标志收口至 `apps/api/app/core/config.py`。

## ADR-003: `main.py` 路由拆解与 `ultra_modules/` 待确认边界
- **决策**：新增 `tests/backend/test_datetime_and_settings.py` 锁定核心路由契约；`main.py` 进一步拆分为独立 `APIRouter` 与 `ultra_modules/` 最终归档方案记入优化任务池待确认。
