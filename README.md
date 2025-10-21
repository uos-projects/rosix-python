# ROSIX Python

ROSIX Python 是 ROSIX（面向资源的系统接口）的完整 Python 实现，为人机物融合系统提供资源导向计算能力。

## 项目简介

ROSIX Python 提供了 ROSIX C 接口的完整 Python 移植，支持以下核心功能：

- **核心资源操作**：资源的打开、读取、写入和管理
- **AI 代理集成**：智能资源交互和规划
- **空间时间上下文**：位置和时间感知的资源管理
- **规则驱动编程**：条件触发和逻辑约束
- **流处理**：实时数据处理和事件驱动计算
- **工作流编排**：复杂的多资源协调

## 快速开始

### 安装

```bash
pip install rosix-python
```

### 基础使用

```python
import rosix

# 打开一个资源
handle = rosix.rosix_open("sensor://temperature/room1", "r")

# 从资源读取数据
data = rosix.rosix_read(handle, 1024)

# 关闭资源
rosix.rosix_close(handle)
```

## 核心功能详解

### 1. 核心资源管理

ROSIX Python 提供了类似 POSIX 的资源操作接口，支持：

- **URI 资源寻址**：使用统一资源标识符访问各种资源
- **多种访问模式**：只读(r)、只写(w)、读写(rw)、追加(a)、创建(c)、独占(x)
- **事件订阅**：支持资源状态变化的实时通知
- **资源关系**：支持资源的层次化管理和关联

```python
# 资源操作示例
handle = rosix.rosix_open("sensor://temperature/room1", "rw")

# 设置资源属性
rosix.rosix_setattr(handle, "unit", "celsius")
rosix.rosix_setattr(handle, "location", "room1")

# 获取资源属性
unit = rosix.rosix_getattr(handle, "unit")
print(f"温度单位: {unit}")

# 调用资源动作
result = rosix.rosix_invoke(handle, "get_temperature", '{"unit": "celsius"}')

# 订阅资源事件
def on_temperature_change(handle, event, userdata):
    print(f"温度变化事件: {event}")

rosix.rosix_subscribe(handle, "update", on_temperature_change)

rosix.rosix_close(handle)
```

### 2. AI 代理集成

提供智能化的资源交互能力：

- **意图驱动交互**：基于自然语言理解用户意图
- **语义理解**：深度理解资源语义和上下文
- **代理间通信**：支持多个 AI 代理的协作
- **学习适应**：持续学习和优化交互策略

```python
# AI 代理示例
agent = rosix.ai.ROSIX_Agent(
    model_uri="gpt-4",
    prompt="你是一个智能建筑管理系统",
    capabilities='["温度控制", "能耗优化", "预测分析"]',
    version="2.0",
    max_tokens=2000,
    temperature=0.3
)

# 创建代理
result = rosix.ai.rosix_agent_create(agent)

# 执行智能任务
context = rosix.ai.ROSIX_AgentContext(
    session_id="building_mgmt",
    user_id="manager",
    intent="优化建筑能耗同时保持舒适度"
)

result = rosix.ai.rosix_agent_invoke(agent_id, context)
print(f"AI 建议: {result.response}")
```

### 3. 空间时间上下文

提供多维度的资源上下文管理：

- **3D 空间定位**：支持三维坐标和方向信息
- **时间状态管理**：基于时间的状态跟踪和趋势分析
- **语义资源配置**：描述资源的能力和本体信息
- **拓扑空间查询**：支持空间和拓扑关系查询

```python
# 空间上下文示例
spatial_ctx = rosix.resource.SpatialContext(
    x=10.5, y=20.3, z=1.8,
    orientation=(0.0, 0.0, 45.0),  # 横滚、俯仰、偏航
    accuracy=0.1,
    coordinate_system="WGS84"
)

# 时间上下文示例
temporal_ctx = rosix.resource.TemporalContext(
    timestamp=1234567890,
    state="active",
    trend="stable",
    confidence=0.95,
    prediction="温度将保持稳定"
)

# 语义配置示例
semantic_profile = rosix.resource.SemanticProfile(
    type="temperature_sensor",
    capabilities='["温度测量", "数据记录"]',
    ontology_uri="http://example.com/ontology#TemperatureSensor",
    version="2.0",
    manufacturer="Acme Corp",
    model="TempSense-2000"
)

# 更新资源上下文
handle = rosix.rosix_open("sensor://temperature/room1", "rw")
rosix.resource.rosix_update_spatial(handle, spatial_ctx)
rosix.resource.rosix_update_temporal(handle, temporal_ctx)
rosix.resource.rosix_update_semantic(handle, semantic_profile)
```

### 4. 规则驱动编程

提供灵活的条件-动作规则系统：

- **条件动作规则**：定义复杂的业务逻辑规则
- **规则集管理**：支持规则的批量管理和执行
- **冲突检测**：自动检测和解决规则冲突
- **规则持久化**：支持规则的保存和导入导出

```python
# 规则引擎示例
rules = [
    rosix.rule.ROSIX_Rule(
        condition="temperature > 28",
        action="turn_on_cooling_system()",
        priority=3,
        description="高温警报"
    ),
    rosix.rule.ROSIX_Rule(
        condition="energy_usage > 2000",
        action="reduce_lighting_intensity()",
        priority=2,
        description="节能措施"
    ),
    rosix.rule.ROSIX_Rule(
        condition="occupancy == 0",
        action="set_eco_mode()",
        priority=1,
        description="无人时启用节能模式"
    )
]

# 定义规则集
rosix.rule.rosix_rule_define("building_management_rules", rules)
rosix.rule.rosix_rule_enable("building_management_rules")

# 执行规则
rule_context = rosix.rule.ROSIX_RuleContext(
    source=handle,
    event_type="temperature_update",
    event_data={"temperature": 30, "room": "conference_room"}
)

result = rosix.rule.rosix_rule_execute(rule_context)
print(f"规则执行结果: {result.action_taken}")
```

### 5. 流处理

提供实时数据流处理能力：

- **实时数据流**：支持高吞吐量的数据流处理
- **过滤转换**：灵活的数据过滤和转换功能
- **聚合批处理**：支持数据聚合和批量处理
- **流持久化**：支持流的持久化和故障恢复

```python
# 流处理示例
def temperature_processor(data, size, context):
    print(f"处理温度数据: {size} 字节")
    # 实际的数据处理逻辑

def humidity_processor(data, size, context):
    print(f"处理湿度数据: {size} 字节")
    # 实际的湿度数据处理逻辑

# 创建数据流
temperature_stream = rosix.stream.ROSIX_Stream(
    source=temperature_handle,
    process=temperature_processor,
    context={"sensor_type": "temperature"},
    buffer_size=2048,
    max_retries=5,
    timeout_ms=10000
)

humidity_stream = rosix.stream.ROSIX_Stream(
    source=humidity_handle,
    process=humidity_processor,
    context={"sensor_type": "humidity"},
    buffer_size=1024,
    max_retries=3,
    timeout_ms=5000
)

# 启动流处理
rosix.stream.rosix_stream_open(temperature_handle, temperature_stream)
rosix.stream.rosix_stream_start(temperature_stream)

# 添加过滤器和转换器
def data_filter(data, size, context):
    return size > 0  # 过滤无效数据

def data_transform(data, size, context):
    print(f"转换 {size} 字节数据")

rosix.stream.rosix_stream_add_filter(temperature_stream, data_filter, None)
rosix.stream.rosix_stream_add_transform(temperature_stream, data_transform, None)
```

### 6. 工作流编排

提供复杂的多资源协调能力：

- **多任务工作流**：定义复杂的多步骤工作流程
- **依赖管理**：自动处理任务间的依赖关系
- **执行监控**：实时监控工作流执行状态
- **模板化创建**：支持基于模板的工作流创建

```python
# 工作流编排示例
def read_sensor_data(context):
    print("读取传感器数据...")
    return rosix.ROSIX_SUCCESS

def analyze_data(context):
    print("分析传感器数据...")
    return rosix.ROSIX_SUCCESS

def control_systems(context):
    print("控制系统...")
    return rosix.ROSIX_SUCCESS

def generate_report(context):
    print("生成管理报告...")
    return rosix.ROSIX_SUCCESS

# 创建任务
tasks = [
    rosix.workflow.ROSIX_Task(
        task_name="read_sensors",
        dependencies=[],
        execute=read_sensor_data,
        context={"sensors": ["temperature", "humidity", "energy"]},
        timeout_seconds=60,
        retry_count=3,
        description="读取所有建筑传感器数据"
    ),
    rosix.workflow.ROSIX_Task(
        task_name="analyze_data",
        dependencies=["read_sensors"],
        execute=analyze_data,
        context={"analysis_type": "trend_analysis"},
        timeout_seconds=120,
        retry_count=2,
        description="分析传感器数据趋势和异常"
    ),
    rosix.workflow.ROSIX_Task(
        task_name="control_systems",
        dependencies=["analyze_data"],
        execute=control_systems,
        context={"systems": ["hvac", "lighting", "security"]},
        timeout_seconds=90,
        retry_count=3,
        description="基于分析结果控制系统"
    ),
    rosix.workflow.ROSIX_Task(
        task_name="generate_report",
        dependencies=["analyze_data"],
        execute=generate_report,
        context={"report_type": "daily_summary"},
        timeout_seconds=30,
        retry_count=1,
        description="生成日常管理报告"
    )
]

# 创建工作流
rosix.workflow.rosix_workflow_create("building_management_workflow")

# 添加任务
for task in tasks:
    rosix.workflow.rosix_workflow_add_task("building_management_workflow", task)

# 验证依赖关系
rosix.workflow.rosix_workflow_validate_dependencies("building_management_workflow")

# 设置调度策略
rosix.workflow.rosix_workflow_set_schedule(
    "building_management_workflow",
    "scheduled",
    '{"cron": "0 */6 * * *", "timezone": "UTC"}'
)

# 执行工作流
execution_context = rosix.workflow.ROSIX_WorkflowContext(
    execution_id="building_mgmt_exec_001",
    workflow_name="building_management_workflow",
    user_data={"building_id": "building_001", "manager": "john_doe"}
)

rosix.workflow.rosix_workflow_start("building_management_workflow", execution_context)
```

## 实际应用场景

### 智能建筑管理

```python
# 智能建筑管理系统示例
def create_building_management_system():
    # 1. 创建 AI 代理
    building_agent = rosix.ai.ROSIX_Agent(
        model_uri="gpt-4",
        prompt="你是一个智能建筑管理系统，负责优化能耗和舒适度",
        capabilities='["能耗优化", "舒适度控制", "预测性维护"]',
        version="3.0"
    )
    rosix.ai.rosix_agent_create(building_agent)
    
    # 2. 创建自动化规则
    automation_rules = [
        rosix.rule.ROSIX_Rule(
            condition="time >= 18:00 AND occupancy == 0",
            action="activate_eco_mode()",
            priority=2,
            description="晚间节能模式"
        ),
        rosix.rule.ROSIX_Rule(
            condition="temperature > 30 AND energy_usage > 1500",
            action="optimize_cooling()",
            priority=3,
            description="高效制冷"
        )
    ]
    rosix.rule.rosix_rule_define("building_automation", automation_rules)
    
    # 3. 创建监控工作流
    rosix.workflow.rosix_workflow_create("building_monitoring")
    
    # 4. 创建数据收集流
    def collect_building_data(data, size, context):
        print(f"收集建筑数据: {size} 字节")
    
    monitoring_stream = rosix.stream.ROSIX_Stream(
        source=1,
        process=collect_building_data,
        context={"building_id": "building_001"},
        buffer_size=8192
    )
    rosix.stream.rosix_stream_open(1, monitoring_stream)
    
    print("智能建筑管理系统创建完成！")

# 运行系统
create_building_management_system()
```

### 工业物联网监控

```python
# 工业物联网监控系统
def create_industrial_iot_system():
    # 创建传感器资源
    sensors = [
        "sensor://temperature/furnace1",
        "sensor://pressure/tank1", 
        "sensor://vibration/motor1",
        "sensor://flow/pipe1"
    ]
    
    handles = []
    for sensor in sensors:
        handle = rosix.rosix_open(sensor, "r")
        handles.append(handle)
        
        # 设置空间上下文
        spatial_ctx = rosix.resource.SpatialContext(
            x=random.uniform(0, 100),
            y=random.uniform(0, 100), 
            z=random.uniform(0, 10)
        )
        rosix.resource.rosix_update_spatial(handle, spatial_ctx)
    
    # 创建监控规则
    safety_rules = [
        rosix.rule.ROSIX_Rule(
            condition="temperature > 1000",
            action="emergency_shutdown()",
            priority=5,
            description="高温紧急停机"
        ),
        rosix.rule.ROSIX_Rule(
            condition="pressure > 50",
            action="pressure_relief()",
            priority=4,
            description="压力释放"
        ),
        rosix.rule.ROSIX_Rule(
            condition="vibration > 10",
            action="schedule_maintenance()",
            priority=3,
            description="安排维护"
        )
    ]
    rosix.rule.rosix_rule_define("safety_rules", safety_rules)
    
    # 创建数据流处理
    def process_sensor_data(data, size, context):
        sensor_type = context.get("sensor_type", "unknown")
        print(f"处理 {sensor_type} 传感器数据: {size} 字节")
    
    for i, handle in enumerate(handles):
        stream = rosix.stream.ROSIX_Stream(
            source=handle,
            process=process_sensor_data,
            context={"sensor_type": f"sensor_{i+1}"}
        )
        rosix.stream.rosix_stream_open(handle, stream)
        rosix.stream.rosix_stream_start(stream)
    
    print("工业物联网监控系统创建完成！")
```

## 安装和配置

### 系统要求

- Python 3.8 或更高版本
- 推荐使用虚拟环境

### 安装方法

```bash
# 使用 pip 安装
pip install rosix-python

# 或者从源码安装
git clone https://github.com/uos-projects/rosix-python.git
cd rosix-python
pip install -e .

# 安装开发依赖
pip install -e ".[dev]"
```

### 依赖项

核心依赖：
- `numpy>=1.21.0` - 数值计算
- `pydantic>=1.10.0` - 数据验证
- `aiohttp>=3.8.0` - 异步HTTP客户端
- `websockets>=10.0` - WebSocket支持
- `orjson>=3.8.0` - 高性能JSON处理

可选依赖：
- `openai>=1.0` - AI功能支持
- `kafka-python>=2.0` - 流处理支持
- `redis>=4.0` - 缓存和消息队列

## 测试和验证

### 运行测试

```bash
# 运行所有测试
python -m pytest tests/

# 运行特定模块测试
python -m pytest tests/test_core.py

# 运行测试并生成覆盖率报告
python -m pytest --cov=rosix tests/
```

### 代码质量检查

```bash
# 代码格式化
black rosix/ tests/ examples/

# 代码检查
flake8 rosix/ tests/ examples/

# 类型检查
mypy rosix/
```

## 文档和资源

- **完整文档**: [rosix-python.readthedocs.io](https://rosix-python.readthedocs.io)
- **API 参考**: 详细的 API 文档和使用示例
- **示例代码**: `examples/` 目录包含基础和高级使用示例
- **测试用例**: `tests/` 目录包含完整的测试套件

## 贡献指南

我们欢迎社区贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详细的贡献指南。

### 如何贡献

1. Fork 项目仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 支持和社区

- **问题报告**: 在 [GitHub Issues](https://github.com/uos-projects/rosix-python/issues) 报告问题
- **功能请求**: 在 [GitHub Discussions](https://github.com/uos-projects/rosix-python/discussions) 讨论新功能
- **社区支持**: 加入我们的社区讨论

## 更新日志

查看 [CHANGELOG.md](CHANGELOG.md) 了解版本更新和变更历史。

## 路线图

- [ ] 支持更多 AI 模型
- [ ] 增强流处理性能
- [ ] 添加可视化工具
- [ ] 支持分布式部署
- [ ] 集成更多协议支持

---

**ROSIX Python** - 让人机物融合系统开发更简单、更智能！
