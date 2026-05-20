# Kaggle数据集下载指南

## 波士顿房价数据集下载步骤

### 方法一：从Kaggle直接下载（推荐）

#### 步骤1：访问数据集页面

打开以下链接之一：

**主要链接**:
- https://www.kaggle.com/datasets/mirzaceylci/the-boston-houseprice-data

**备用链接**:
- https://www.kaggle.com/datasets/vikrishnan/boston-house-prices

#### 步骤2：登录Kaggle账户

1. 如果您还没有Kaggle账户：
   - 访问 https://www.kaggle.com
   - 点击"Register"注册新账户
   - 使用邮箱注册（推荐使用学校邮箱）

2. 如果您已有账户：
   - 点击右上角的"Log In"
   - 输入用户名/邮箱和密码

#### 步骤3：下载数据集

在数据集页面：

1. 找到并点击 **"Download"** 按钮（通常在页面右上角）
2. 等待下载完成
3. 下载的文件通常是ZIP格式，解压后会得到CSV文件

#### 步骤4：将文件放入项目目录

1. 解压下载的文件
2. 将CSV文件重命名为 `boston_housing.csv`
3. 将文件移动到项目目录的 `data/` 文件夹中

**最终文件路径应该是**:
```
e:\works\p1\data\boston_housing.csv
```

---

### 方法二：使用sklearn内置数据集（快速替代方案）

如果您在下载Kaggle数据集时遇到困难，可以使用Python的scikit-learn库直接加载波士顿房价数据集。

#### 优点：
- ✅ 无需手动下载
- ✅ 数据立即可用
- ✅ 适合学习和测试

#### 缺点：
- ⚠️ 数据集较旧（已被弃用，但功能正常）
- ⚠️ 缺少某些原始特征的文档

#### 使用方法：

```python
from sklearn.datasets import load_boston
import pandas as pd

# 加载数据集
boston = load_boston()

# 转换为DataFrame
df = pd.DataFrame(boston.data, columns=boston.feature_names)

# 添加目标变量（房价）
df['MEDV'] = boston.target

# 查看数据
print(df.head())
```

---

### 方法三：从其他来源下载

如果您无法访问Kaggle，可以尝试以下替代来源：

#### 来源1：UCI机器学习库
- 链接：https://archive.ics.uci.edu/ml/machine-learning-databases/housing/
- 文件名：`housing.data`
- 注意：数据使用空格分隔，需要特殊处理

#### 来源2：GitHub
- 搜索 "boston housing dataset csv"
- 多个开源项目托管了清洗后的CSV版本

---

## 数据集验证

无论使用哪种方法获取数据，下载完成后请验证：

### 检查1：文件是否存在
```bash
# Windows
dir e:\works\p1\data\

# 或在Python中
import os
print(os.path.exists('e:\\works\\p1\\data\\boston_housing.csv'))
```

### 检查2：数据是否正确加载
```python
import pandas as pd

# 尝试加载数据
df = pd.read_csv('e:\\works\\p1\\data\\boston_housing.csv')

# 查看基本信息
print(f"数据集形状: {df.shape}")
print(f"\n列名: {df.columns.tolist()}")
print(f"\n前5行数据:")
print(df.head())
```

### 检查3：数据完整性

波士顿房价数据集应该包含：
- ✅ 506条记录（样本）
- ✅ 14列（13个特征 + 1个目标变量MEDV）
- ✅ 不应有大量缺失值

---

## 下载后操作清单

- [ ] 从Kaggle下载数据集（或使用替代方案）
- [ ] 解压文件（如有必要）
- [ ] 将CSV文件重命名为 `boston_housing.csv`
- [ ] 创建 `data/` 目录（如不存在）
- [ ] 将文件移动到 `e:\works\p1\data\boston_housing.csv`
- [ ] 验证文件可以正常读取
- [ ] 在Jupyter Notebook中加载数据

---

## 常见问题及解决方案

### 问题1：Kaggle网站加载缓慢或无法访问

**解决方案**：
1. 尝试使用VPN
2. 使用方法二（sklearn内置数据集）
3. 使用方法三（其他来源）

### 问题2：下载需要Kaggle API密钥

**解决方案**：
1. 创建Kaggle账户
2. 进入Account设置
3. 点击"Create New API Token"
4. 下载kaggle.json文件
5. 配置API密钥

### 问题3：下载的文件格式不正确

**解决方案**：
- 确保下载的是CSV文件，不是notebook或代码文件
- 检查文件扩展名是否为.csv

### 问题4：数据列名不匹配

**解决方案**：
- 波士顿房价数据集的标准列名：
  - CRIM, ZN, INDUS, CHAS, NOX, RM, AGE, DIS, RAD, TAX, PTRATIO, B, LSTAT, MEDV
- 如果列名不同，可能需要手动重命名

---

## 下一步

完成数据集下载和验证后，请告知我，我们将开始：

1. **数据探索与预处理（EDA）**
2. **数据清洗与转换**
3. **线性回归建模**
4. **结果可视化与解释**

---

*创建时间：2026年5月17日*
