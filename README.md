# 供应链运营绩效分析与优化
# Supply Chain Performance Analysis & Optimization

## 一、项目简介 | Project Overview

本项目是一个基于 Python 的供应链数据分析与可视化项目，模拟零售企业的订单履约、供应商、库存及运输业务场景。

项目通过数据清洗、关键绩效指标（KPI）计算和交互式 Dashboard，识别供应链运营中的潜在问题，并提出针对性的优化建议。

**项目目标：**
- 分析订单履约表现，识别交付延迟问题。
- 评估不同供应商维度的订单交付表现。
- 识别库存不足风险及潜在补货需求。
- 比较不同运输方式的成本与履约效率。
- 通过数据分析为供应链运营决策提供参考。

> 数据说明：本项目使用自行生成的模拟数据（Synthetic Data），仅用于学习、分析和作品集展示，不代表任何真实企业的经营数据或实际改善成果。

## 二、项目工具 | Tech Stack

| 工具 | 使用目的 |
|---|---|
| Python | 数据处理与分析 |
| Pandas | 数据清洗、分组与指标计算 |
| Streamlit | 交互式 Dashboard |
| Plotly | 数据可视化 |
| Excel | 数据检查与分析辅助 |
| GitHub | 项目版本管理与作品展示 |

## 三、数据集介绍 | Dataset

项目使用两份模拟数据：

### 1. 订单数据（orders.csv）

包含 1,200 条模拟订单记录，主要字段包括：

- Order ID：订单编号
- Order Date：下单日期
- Promised Date：承诺交付日期
- Delivery Date：实际交付日期
- SKU：库存管理单位
- Product Name：商品名称
- Supplier：关联供应商
- Region：销售地区
- Shipping Mode：运输方式
- Ordered Quantity：订购数量
- Delivered Quantity：实际交付数量
- Freight Cost：运输费用

### 2. 库存数据（inventory.csv）

包含 8 个 SKU 的模拟库存快照，主要字段包括：

- SKU：商品库存编码
- Product Name：商品名称
- On-hand Quantity：当前库存数量
- Reorder Point：补货点
- Average Daily Demand：平均每日需求
- Unit Cost：单位成本

## 四、核心指标 | Key Performance Indicators

| 指标 | 英文名称 | 计算方式 |
|---|---|---|
| 准时交付率 | On-Time Delivery Rate | 按时交付订单数 / 已交付订单数 |
| 订单满足率 | Fill Rate | 实际交付数量 / 订购数量 |
| 平均履约时间 | Average Fulfillment Time | 实际交付日期 - 下单日期 |
| 供应商维度准时交付率 | Supplier OTD | 按时交付订单数 / 该供应商已交付订单数 |
| 库存可用天数 | Days of Inventory | 当前库存 / 平均每日需求 |
| 运输费用 | Freight Cost | 运输费用字段汇总 |

注：Supplier OTD 在本项目中是按订单数据中的 Supplier 字段分组计算的订单交付表现，并不等同于供应商采购订单的实际准时到货率。

## 五、数据分析结果 | Key Findings

基于本项目模拟数据，得到以下分析结果：

### 1. 订单履约分析

- 总订单数量：1,200 笔。
- 已交付订单：1,112 笔。
- 未完成订单：88 笔。
- 准时交付率：47.3%。
- 订单满足率：81.1%。
- 平均履约时间：6.1 天。

分析发现：已交付订单中存在较高比例的延迟交付，需要进一步分析供应商、运输方式及其他履约环节。

### 2. 供应商表现分析

Metro Wholesale 的供应商维度准时交付率最低，为 13.7%。

相比之下，Greenfield Trading 的对应指标为 77.8%。

分析发现：不同供应商关联订单的交付表现存在明显差异。

建议进一步调查延迟原因，建立供应商绩效跟踪机制，并评估备用供应商的可行性。

### 3. 库存风险分析

- SKU 总数：8 个。
- 低于补货点的 SKU：0 个。
- 库存可用天数低于 15 天的 SKU：2 个。

Wireless Mouse 的库存可用天数约为 12.5 天，Monitor Stand 约为 14.4 天。

分析发现：虽然目前没有商品低于补货点，但部分商品的库存覆盖时间相对较短，值得持续监控。

### 4. 运输效率分析

| 运输方式 | 平均履约时间 | 平均每单运输费用 |
|---|---:|---:|
| Express | 3.6 天 | $16.78 |
| Standard | 6.3 天 | $11.65 |
| Economy | 9.0 天 | $8.66 |

分析发现：

- Express 运输速度较快，但运输费用较高。
- Standard 在成本与时效之间相对均衡。
- Economy 运输成本较低，但履约时间较长。

建议根据订单紧急程度、客户交付要求和运输成本选择合适的运输方式。

## 六、业务优化建议 | Recommendations

基于上述分析，提出以下优化方向：

**1. 优化订单履约管理**
- 持续跟踪延迟订单。
- 分析不同地区和运输方式的交付表现。
- 建立订单异常预警机制。

**2. 提升供应商协同效率**
- 建立供应商绩效评价机制。
- 定期跟踪供应商关联订单的延迟情况。
- 对表现较差的供应商进一步调查原因。

**3. 加强库存管理**
- 持续监控低库存覆盖天数的 SKU。
- 根据需求变化调整补货计划。
- 合理设置安全库存和补货点。

**4. 优化运输方式选择**
- 根据订单紧急程度配置运输方式。
- 平衡物流成本与客户交付时效。
- 定期比较不同运输方式的成本和效率。

## 七、Dashboard 展示 | Dashboard Features

本项目通过 Streamlit 构建交互式供应链分析 Dashboard，支持中英文界面切换。

主要模块包括：

- Executive Summary：管理层摘要
- Order Overview：订单履约分析
- Supplier Performance：供应商表现分析
- Inventory Analysis：库存分析
- Transportation Analysis：运输效率分析
- KPI Definitions：指标口径与数据说明

## 八、项目运行方式 | How to Run

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动 Dashboard

```bash
streamlit run app.py
```

### 3. 本地访问

在浏览器打开：

http://localhost:8501

## 九、项目目录 | Project Structure

```text
supply-chain-performance-analysis/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    ├── orders.csv
    └── inventory.csv
```

## 十、项目总结 | Conclusion

通过本项目，完成了从模拟业务数据整理、数据清洗、供应链 KPI 计算、业务问题识别到交互式 Dashboard 展示的完整分析流程。

项目重点展示了订单履约分析、库存管理、供应商表现分析和物流运输效率分析等方面的基础能力。

**学习与实践技能：**
- Python 数据处理与分析
- Pandas 数据操作
- Streamlit Dashboard 开发
- Plotly 数据可视化
- 供应链 KPI 分析
- 业务问题识别与优化建议

---


**数据来源：模拟数据**
