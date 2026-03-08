# N皇后问题求解器

这是一个使用回溯算法解决经典N皇后问题的Python项目。

## 问题描述

N皇后问题是一个经典的组合数学问题：在N×N的棋盘上放置N个皇后，使得它们互不攻击。皇后可以攻击同一行、同一列或同一对角线上的其他棋子。

## 项目结构

```
.
├── src/
│   ├── __init__.py
│   └── n_queens_solver.py    # 核心求解器实现
├── tests/
│   ├── __init__.py
│   └── test_n_queens_solver.py  # 单元测试
├── requirements.txt
└── README.md
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 作为模块使用

```python
from src.n_queens_solver import NQueensSolver, solve_n_queens

# 方法1：使用类
solver = NQueensSolver(8)
solutions = solver.solve()
print(f"8皇后问题有 {len(solutions)} 个解")

# 打印第一个解
print(solver.print_solution(0))

# 方法2：使用便捷函数
solutions = solve_n_queens(4)
print(f"4皇后问题有 {len(solutions)} 个解")
```

### 直接运行

```bash
python src/n_queens_solver.py
```

## 运行测试

```bash
# 运行所有测试
pytest

# 运行并显示详细信息
pytest -v

# 运行特定测试
pytest tests/test_n_queens_solver.py::TestNQueensSolver::test_n4_has_two_solutions -v
```

## 已知解的数量

| N | 解的数量 |
|---|---------|
| 1 | 1       |
| 2 | 0       |
| 3 | 0       |
| 4 | 2       |
| 5 | 10      |
| 6 | 4       |
| 7 | 40      |
| 8 | 92      |

## 算法说明

本项目使用**回溯算法**（Backtracking）求解：

1. 逐行放置皇后
2. 在每一行尝试每一列
3. 检查放置位置是否安全（不与其他皇后冲突）
4. 如果安全，递归处理下一行
5. 如果所有行都放置成功，记录解
6. 回溯，尝试其他可能的位置

时间复杂度：O(N!)
空间复杂度：O(N)

## 许可证

MIT License
