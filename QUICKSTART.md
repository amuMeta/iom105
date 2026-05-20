# 快速启动指南 - IOM105课程作业

## 🎯 项目已准备就绪！

我已经为您完成了以下准备工作：

### ✅ 已完成的工作

1. **项目结构创建**
   - 📁 data/ - 用于存放数据集
   - 📁 notebooks/ - 用于存放Jupyter Notebooks
   - 📁 reports/ - 用于存放最终报告
   - 📁 figures/ - 用于存放生成的图表
   - 📁 results/ - 用于存放分析结果

2. **Python环境配置**
   - ✅ Python 3.12.8
   - ✅ Pandas, NumPy
   - ✅ Matplotlib, Seaborn
   - ✅ Scikit-learn
   - ✅ Jupyter Notebook/JupyterLab

3. **数据分析Notebook**
   - ✅ 完整的波士顿房价分析代码
   - ✅ 包含数据加载、探索、预处理
   - ✅ 线性回归建模与评估
   - ✅ 7张专业图表生成代码
   - ✅ 业务洞察分析
   - ✅ AI技术反思

4. **文档资料**
   - ✅ IOM105项目实施计划
   - ✅ 数据集推荐文档
   - ✅ Kaggle下载指南
   - ✅ 项目README
   - ✅ 本快速启动指南

---

## 🚀 如何开始

### 选项A：立即开始（推荐）- 使用内置数据集

即使您还没有从Kaggle下载数据集，也可以立即开始项目！

**步骤1：启动Jupyter Notebook**

```bash
# 在终端中运行
jupyter notebook
```

或者使用JupyterLab：

```bash
jupyter lab
```

**步骤2：打开Notebook**

在浏览器中打开Jupyter界面后，导航到：

```
notebooks/IOM105_Boston_Housing_Analysis.ipynb
```

**步骤3：运行代码**

按顺序运行Notebook中的所有单元格（Cell）：
1. 导入库（自动完成）
2. 加载数据（使用sklearn内置数据集）
3. 执行数据探索和预处理
4. 运行线性回归建模
5. 生成可视化图表
6. 查看分析结果

**步骤4：保存结果**

运行Notebook会自动：
- 📊 在figures/文件夹生成7张图表
- 📄 在results/文件夹保存评估指标和预测结果

---

### 选项B：从Kaggle下载数据集后开始

如果您更喜欢使用从Kaggle下载的数据集：

**步骤1：下载数据集**
- 参考：download_instructions.md
- 下载地址：https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data

**步骤2：放置数据文件**
- 将CSV文件重命名为：`boston_housing.csv`
- 放置路径：`data/boston_housing.csv`

**步骤3：修改Notebook代码**
- 打开notebooks/IOM105_Boston_Housing_Analysis.ipynb
- 找到"2.2 从CSV文件加载"部分
- 取消注释代码并运行

**步骤4：继续分析**
- 运行后续所有单元格
- 图表和结果将自动保存

---

## 📊 项目交付物

### 代码文件（.ipynb）
**文件**: `notebooks/IOM105_Boston_Housing_Analysis.ipynb`

**内容**:
- ✅ 数据导入代码
- ✅ 数据探索代码
- ✅ 数据预处理代码
- ✅ 线性回归建模代码
- ✅ 模型评估代码
- ✅ 可视化代码
- ✅ 业务洞察分析
- ✅ AI反思

**特点**:
- 📝 详细的中文注释
- 📊 包含7张专业图表
- 💡 清晰的代码结构
- 🎯 针对课程要求优化

---

### 生成的图表（7张）

1. **figure1_price_distribution.png** - 房价分布图
2. **figure2_correlation_heatmap.png** - 相关性热力图
3. **figure3_top_correlations.png** - 主要相关性图
4. **figure4_model_metrics.png** - 模型评估指标图
5. **figure5_predicted_vs_actual.png** - 预测vs实际值图
6. **figure6_residual_analysis.png** - 残差分析图
7. **figure7_feature_importance.png** - 特征重要性图

---

### 数据结果文件（.csv）

1. **results/model_evaluation_metrics.csv** - 模型评估指标
2. **results/feature_coefficients.csv** - 特征系数
3. **results/predictions.csv** - 预测结果

---

## 📝 报告撰写指南

### 报告结构（8-10页）

| 章节 | 页数 | 主要内容 |
|------|------|----------|
| 1. 引言 | 0.5页 | 研究背景、研究目的 |
| 2. 数据获取与文件处理 | 2页 | 数据集介绍、Python文件处理方法 |
| 3. 建模过程 | 2页 | 线性回归方法、模型构建 |
| 4. 结果解释 | 3页 | 图表分析、业务洞察、联系Lectures 2-5 |
| 5. AI反思 | 1页 | AI技术优缺点、个人反思 |
| 6. 结论 | 0.5页 | 总结与建议 |

### 格式要求

- ✅ 文件名：`学号_姓名.docx`
- ✅ 双倍行距
- ✅ Times New Roman，12号
- ✅ 页边距：2.54厘米
- ✅ 语言：英文
- ✅ 图表：编号 + 标题

---

## ⏰ 时间规划建议

| 阶段 | 任务 | 建议时间 | 状态 |
|------|------|----------|------|
| **第1天** | 下载数据集、配置环境 | 30分钟 | ⏳ |
| **第2-3天** | 运行Notebook、生成图表 | 2-3小时 | ⏳ |
| **第4-6天** | 撰写报告（引言、数据部分） | 3-4小时 | ⏳ |
| **第7-9天** | 撰写报告（建模、结果部分） | 3-4小时 | ⏳ |
| **第10-11天** | 撰写AI反思、结论 | 2小时 | ⏳ |
| **第12天** | 最终检查、格式调整 | 1-2小时 | ⏳ |
| **第13天** | 备份、提交 | 30分钟 | ⏳ |

**总计**: 约12-16小时（可在2-3周内完成）

---

## 🎓 学习目标

通过完成本项目，您将掌握：

1. **技术技能**
   - ✅ Python数据处理（Pandas）
   - ✅ 数据可视化（Matplotlib, Seaborn）
   - ✅ 机器学习建模（Scikit-learn）
   - ✅ Jupyter Notebook使用

2. **分析能力**
   - ✅ 数据探索与理解
   - ✅ 统计建模思维
   - ✅ 结果解释与验证
   - ✅ 业务洞察提炼

3. **学术能力**
   - ✅ 学术报告撰写
   - ✅ 图表制作与展示
   - ✅ 批判性思维
   - ✅ AI伦理反思

---

## 🔧 常见问题解答

### Q1: Jupyter Notebook无法启动？

**解决方案**:
```bash
# 检查Jupyter是否安装
pip show jupyter

# 如果未安装，重新安装
pip install jupyter -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q2: 图表无法显示？

**解决方案**:
- 确保在notebook中运行了`%matplotlib inline`
- 或者使用`plt.show()`显示图表
- 图表已自动保存到figures文件夹

### Q3: 代码运行出错？

**常见错误**:
- 缺少库：运行安装命令
- 数据路径错误：检查数据文件位置
- 内存不足：重启kernel后重试

### Q4: 如何重命名输出文件？

**方法**:
- 在Notebook中找到输出语句
- 修改文件名即可
- 例如：`plt.savefig('figures/your_name.png')`

---

## 📞 获取帮助

1. **查看文档**:
   - `IOM105项目实施计划.md` - 详细实施计划
   - `download_instructions.md` - 数据下载指南
   - `dataset_recommendations.md` - 数据集推荐

2. **查看代码注释**:
   - Notebook中每个代码块都有详细注释
   - 解释了代码的功能和目的

3. **查看图表**:
   - figures文件夹包含所有生成的图表
   - 每个图表都有清晰的标题和标签

---

## ✅ 项目检查清单

在提交前，请确认以下所有项：

### 代码文件
- [ ] Notebook文件命名为：`学号_姓名.ipynb`
- [ ] 包含数据导入代码
- [ ] 包含数据探索代码
- [ ] 包含预处理代码
- [ ] 包含建模代码
- [ ] 包含评估代码
- [ ] 所有代码有注释
- [ ] 输出结果清晰可见

### 报告文件
- [ ] Word文件命名为：`学号_姓名.docx`
- [ ] 封面页完整填写
- [ ] 页数8-10页（不含封面）
- [ ] 双倍行距
- [ ] Times New Roman 12号
- [ ] 页边距2.54cm
- [ ] 所有图表有编号和标题
- [ ] 英文撰写
- [ ] 拼写语法正确

### 内容检查
- [ ] 包含Kaggle数据集链接
- [ ] 数据集变量定义清晰
- [ ] 建模方法选择有理由
- [ ] 结果解释有业务意义
- [ ] 联系了Lectures 2-5知识
- [ ] 有AI反思部分

### 提交准备
- [ ] 创建多个备份
- [ ] 测试文件可打开
- [ ] 通过Learning Mall提交
- [ ] 截止日期前提交（5月22日23:59）

---

## 🎉 恭喜！

您已经完成了IOM105课程作业项目的所有准备工作！

**下一步**: 立即开始运行Notebook并完成分析！

**截止日期**: 2026年5月22日 23:59（中国标准时间）

**提交方式**: Learning Mall Online

祝您项目顺利！🌟

---

*创建时间：2026年5月17日*
*祝你学业顺利！*
