# IOM105课程作业项目 - 房价预测分析

## 项目概述

本项目是西交利物浦大学IOM105课程的个人课程作业，旨在使用线性回归方法对波士顿房价数据集进行分析。

## 项目结构

```
IOM105/
├── data/                          # 数据文件夹
│   └── (需要添加数据集文件)
├── notebooks/                     # Jupyter Notebooks
│   └── (分析代码将保存于此)
├── reports/                       # 报告文件夹
│   └── (最终报告将保存于此)
├── .trae/
│   └── documents/
│       └── IOM105项目实施计划.md
├── dataset_recommendations.md     # 数据集推荐文档
├── README.md                      # 项目说明文件
└── IOM105_CW_Guidelines.pdf       # 课程作业指南
```

## 下一步操作

### 1. 下载数据集

**数据集名称**: House Price Prediction (Boston Housing Dataset)

**下载步骤**:
1. 访问Kaggle: https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data
2. 登录您的Kaggle账户（如果还没有，需要先注册）
3. 点击"Download"按钮下载数据集
4. 将下载的文件（应为CSV格式）保存到 `data/` 文件夹中

**备用数据集**:
如果上述数据集无法访问，可以尝试：
- https://www.kaggle.com/datasets/vikrishnan/boston-house-prices
- 或者使用sklearn内置的波士顿房价数据集

### 2. 重命名数据集文件

下载后，将数据文件重命名为 `boston_housing.csv` 并放置在 `data/` 目录中。

### 3. 数据集变量说明

波士顿房价数据集包含以下变量：

| 变量名 | 说明 |
|--------|------|
| CRIM | 城镇人均犯罪率 |
| ZN | 住宅用地超过25000平方英尺的比例 |
| INDUS | 城镇非零售业务用地比例 |
| CHAS | 查尔斯河虚拟变量（1表示在河边，0表示不在） |
| NOX | 一氧化氮浓度（每千万分之一） |
| RM | 住宅平均房间数 |
| AGE | 1940年前建造的自住房屋比例 |
| DIS | 到五个波士顿就业中心的加权距离 |
| RAD | 辐射状高速公路的可达性指数 |
| TAX | 每10000美元的全额财产税率 |
| PTRATIO | 城镇师生比例 |
| B | 1000(Bk - 0.63)^2，其中Bk是城镇黑人的比例 |
| LSTAT | 低收入人群比例（%） |
| MEDV | 自有住房的中位数价值（单位：千美元）（目标变量） |

### 4. 启动Jupyter Notebook

安装完所有依赖后，可以启动Jupyter Notebook：

```bash
jupyter notebook
```

或者使用JupyterLab：

```bash
jupyter lab
```

## 项目进度追踪

- [x] 第一阶段：数据集选择与获取
- [ ] 第二阶段：Python环境准备与数据导入
- [ ] 第三阶段：数据探索与预处理（EDA）
- [ ] 第四阶段：建模实施（线性回归）
- [ ] 第五阶段：结果解释与可视化
- [ ] 第六阶段：Jupyter Notebook代码整理与完善
- [ ] 第七阶段：Word报告撰写
- [ ] 第八阶段：最终检查与提交

## 重要日期

- **项目截止日期**: 2026年5月22日 23:59（中国标准时间）
- **提交方式**: 通过Learning Mall Online提交
- **作业占比**: 40%的最终成绩

## 评分标准

| 评分项 | 权重 |
|--------|------|
| 数据获取和文件处理 | 20% |
| 建模 | 20% |
| 结果解释 | 30% |
| AI反思 | 10% |
| Jupyter Notebook质量 | 10% |
| Word报告质量 | 10% |

## 技术栈

- **编程语言**: Python 3.12+
- **数据分析**: Pandas, NumPy
- **机器学习**: Scikit-learn
- **可视化**: Matplotlib, Seaborn
- **开发环境**: Jupyter Notebook / JupyterLab

## 注意事项

1. 确保数据集文件格式为CSV或TXT
2. 所有代码文件需要详细注释
3. 报告必须使用英文撰写
4. 遵循课程指南中的格式要求（双倍行距、Times New Roman 12号、2.54cm边距）

## 联系方式

如有疑问，请参考课程作业指南或联系课程导师。

---

*创建时间：2026年5月17日*
*课程：IOM105 - Artificial Intelligence for Managerial Decision Making*
