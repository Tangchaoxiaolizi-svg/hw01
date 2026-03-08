"""
八皇后问题求解器包。

这是一个使用回溯算法解决N皇后问题的Python包。
"""

from .n_queens_solver import NQueensSolver, solve_n_queens

__all__ = ["NQueensSolver", "solve_n_queens"]
