# HelloAgents 项目工作原理流程图

## Mermaid 流程图

```mermaid
flowchart TD
    %% 用户输入层
    A[用户输入] --> B{选择智能体类型}
    
    %% 智能体选择
    B --> C1[SimpleAgent<br/>基础对话]
    B --> C2[ReActAgent<br/>推理行动]
    B --> C3[ReflectionAgent<br/>反思优化]
    B --> C4[PlanAndSolveAgent<br/>规划执行]
    
    %% 核心处理层
    C1 --> D[LLM 调用]
    C2 --> E[工具调用决策]
    C3 --> F[反思迭代]
    C4 --> G[任务分解]
    
    %% LLM 处理
    D --> H[生成响应]
    
    %% ReAct 流程
    E --> I{是否需要工具}
    I -->|是| J[调用工具]
    I -->|否| H
    J --> K[工具执行]
    K --> L[结果整合]
    L --> E
    
    %% Reflection 流程
    F --> M[生成初始响应]
    M --> N[自我反思]
    N --> O{需要改进}
    O -->|是| P[优化响应]
    O -->|否| H
    P --> N
    
    %% PlanAndSolve 流程
    G --> Q[制定计划]
    Q --> R[执行步骤]
    R --> S{步骤完成}
    S -->|否| R
    S -->|是| T[整合结果]
    T --> H
    
    %% 输出层
    H --> U[最终响应]
    
    %% 系统组件
    subgraph "LLM 系统"
        V[HelloAgentsLLM<br/>统一接口]
        W[多提供商支持<br/>OpenAI/DeepSeek/Qwen等]
    end
    
    subgraph "工具系统"
        X[ToolRegistry<br/>工具注册表]
        Y[内置工具集<br/>计算器/搜索/RAG等]
        Z[ToolChain<br/>工具链管理]
    end
    
    subgraph "记忆系统"
        AA[MemoryManager<br/>记忆管理]
        AB[记忆类型<br/>情景/语义/感知/工作]
        AC[存储后端<br/>Qdrant/Neo4j/文档]
    end
    
    subgraph "协议系统"
        AD[协议支持<br/>MCP/A2A/ANP]
    end
    
    %% 连接系统组件
    V --> D
    X --> J
    AA --> F
    AA --> G
    
    %% 样式定义
    classDef user fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef agent fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef llm fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef tool fill:#fff3e0,stroke:#e65100,stroke-width:2px
    classDef memory fill:#fce4ec,stroke:#880e4f,stroke-width:2px
    classDef protocol fill:#e0f2f1,stroke:#004d40,stroke-width:2px
    classDef output fill:#fafafa,stroke:#424242,stroke-width:2px
    
    class A user
    class C1,C2,C3,C4 agent
    class V,W llm
    class X,Y,Z tool
    class AA,AB,AC memory
    class AD protocol
    class U output
```

## 详细工作流程说明

### 1. 用户输入与智能体选择
- **用户输入**：用户提供任务或问题
- **智能体选择**：根据任务类型选择合适的智能体范式

### 2. 智能体处理流程

#### SimpleAgent（基础对话）
- 直接调用 LLM 生成响应
- 适用于简单的问答和对话场景

#### ReActAgent（推理行动）
```
Thought → Action → Observation → Thought → ... → Final Answer
```
- **推理**：分析问题，决定是否需要工具
- **行动**：调用合适的工具
- **观察**：获取工具执行结果
- **迭代**：基于结果继续推理，直到问题解决

#### ReflectionAgent（反思优化）
```
初始响应 → 自我反思 → 优化响应 → 再次反思 → ... → 最终响应
```
- **生成**：创建初始解决方案
- **反思**：评估解决方案质量
- **优化**：基于反思结果改进方案
- **迭代**：重复反思优化过程

#### PlanAndSolveAgent（规划执行）
```
任务分解 → 制定计划 → 执行步骤 → 整合结果
```
- **分解**：将复杂任务拆分为子任务
- **规划**：制定执行顺序和策略
- **执行**：按计划逐步执行
- **整合**：汇总所有步骤的结果

### 3. 核心系统组件

#### LLM 系统
- **统一接口**：支持多种 LLM 提供商
- **自动检测**：根据配置自动选择合适的提供商
- **流式响应**：默认支持流式输出

#### 工具系统
- **注册管理**：支持 Tool 对象和函数注册
- **智能调用**：自动参数解析和类型转换
- **工具链**：支持复杂工具组合

#### 记忆系统
- **多类型支持**：情景记忆、语义记忆、感知记忆、工作记忆
- **检索增强**：基于内容的记忆检索
- **存储后端**：支持多种数据库和存储方案

#### 协议系统
- **MCP**：模型上下文协议
- **A2A**：智能体间通信协议
- **ANP**：智能体网络协议

### 4. 数据流向
1. **输入**：用户任务 → 智能体选择
2. **处理**：智能体逻辑 → LLM/工具调用 → 记忆访问
3. **输出**：最终响应 → 用户
4. **反馈**：执行结果 → 记忆系统存储

这个流程图展示了 HelloAgents 项目的完整工作流程，从用户输入到最终响应的全过程，以及各个系统组件之间的协作关系。