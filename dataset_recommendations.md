# Kaggle线性回归数据集推荐

## 推荐数据集列表

### 1. Advertising Dataset（广告数据集）⭐ 推荐
**链接**: https://www.kaggle.com/datasets/karthickveerakumar/advertising-dataset

**优点**:
- 简单易懂，非常适合入门
- 数据量适中（200条记录）
- 变量清晰，容易分析
- 常用于教学案例

**数据集说明**:
| 变量名 | 类型 | 说明 |
|--------|------|------|
| TV | 数值型 | TV广告预算 |
| Radio | 数值型 | 广播广告预算 |
| Newspaper | 数值型 | 报纸广告预算 |
| Sales | 数值型 | 产品销售额（目标变量） |

**建模任务**:
- 目标：预测销售额
- 自变量：TV、Radio、Newspaper广告预算
- 方法：多元线性回归

---

### 2. House Price Prediction（房价预测）⭐ 推荐
**链接**: https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data

**优点**:
- 经典数据集，学术认可度高
- 包含多种特征（房间数、犯罪率等）
- 可视化丰富
- 有丰富的参考资源

**数据集说明**（波士顿房价数据集）:
| 变量名 | 说明 |
|--------|------|
| CRIM | 城镇人均犯罪率 |
| ZN | 住宅用地超过25000平方英尺的比例 |
| INDUS | 城镇非零售业务用地比例 |
| CHAS | 查尔斯河虚拟变量 |
| NOX | 一氧化氮浓度 |
| RM | 住宅平均房间数 |
| AGE | 1940年前建造的自住房屋比例 |
| DIS | 到五个波士顿就业中心的距离 |
| RAD | 辐射状高速公路的可达性指数 |
| TAX | 每10000美元的全额财产税率 |
| PTRATIO | 城镇师生比例 |
| B | 1000(Bk - 0.63)^2，其中Bk是城镇黑人的比例 |
| LSTAT | 低收入人群比例 |
| MEDV | 自有住房的中位数价值（目标变量） |

**建模任务**:
- 目标：预测房屋价格
- 自变量：上述13个特征
- 方法：多元线性回归

---

### 3. Store Sales Dataset（商店销售数据集）
**链接**: https://www.kaggle.com/competitions/store-sales-time-series-forecasting

**优点**:
- 数据量大（300万+条记录）
- 真实商业场景
- 可探索多种分析方法

**数据集文件**:
- train.csv: 销售数据（主要数据）
- stores.csv: 商店信息
- oil.csv: 每日油价
- holidays_events.csv: 假期事件

**注意**: 这个数据集较大，处理可能需要更多时间

---

### 4. Realistic Sales Revenue Dataset（真实销售数据集）
**链接**: https://www.kaggle.com/datasets/karthickveerakumar/sales-revenue-data

**优点**:
- 真实的销售数据
- 适合预测建模
- 包含多个销售相关变量

---

## 选择建议

### 根据难度选择：

**初级（推荐初学者）**:
- ✅ Advertising Dataset
- ✅ House Price Prediction

**中级**:
- Realistic Sales Revenue Dataset

**高级**:
- Store Sales Dataset

### 根据分析目的选择：

**如果想分析营销效果**:
- ✅ Advertising Dataset（分析广告预算对销售的影响）

**如果想分析房地产**:
- ✅ House Price Prediction（分析影响房价的因素）

**如果想分析零售运营**:
- ✅ Store Sales Dataset（分析商店销售模式）

**如果想分析商业收入**:
- ✅ Realistic Sales Revenue Dataset

---

## 下一步操作

1. **访问Kaggle网站**（需要注册账户）
2. **选择您想要的数据集**
3. **下载数据集到本地**
4. **记录数据集链接**（报告中需要）
5. **记录数据集变量说明**（报告中需要）

---

## 推荐：Advertising Dataset

**理由**：
1. ✅ 变量简单，4个变量容易理解
2. ✅ 样本量适中（200条），适合课程作业
3. ✅ 业务场景清晰：分析广告投放效果
4. ✅ 易于可视化和结果解释
5. ✅ 可以联系课程知识（如营销策略、预算分配等）

**适合的业务洞察**：
- 哪种广告渠道最有效？
- 如何优化广告预算分配？
- 不同广告渠道的协同效应

---

*创建时间：2026年5月17日*
