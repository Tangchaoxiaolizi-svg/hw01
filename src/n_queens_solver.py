"""
N皇后问题求解器。

使用回溯算法解决经典的N皇后问题。
"""

from typing import List, Tuple


class NQueensSolver:
    """
    N皇后问题求解器类。
    
    使用回溯算法在N×N的棋盘上放置N个皇后，使得它们互不攻击。
    皇后可以攻击同一行、同一列或同一对角线上的其他棋子。
    
    Attributes:
        n (int): 棋盘大小和皇后数量
        solutions (List[List[int]]): 所有找到的解，每个解是一个列表，
                                     表示每行皇后所在的列位置
    """
    
    def __init__(self, n: int):
        """
        初始化求解器。
        
        Args:
            n: 棋盘大小（N×N）和皇后数量
            
        Raises:
            ValueError: 如果n不是正整数
        """
        if not isinstance(n, int) or n < 1:
            raise ValueError("n必须是正整数")
        self.n = n
        self.solutions: List[List[int]] = []
    
    def _is_safe(self, board: List[int], row: int, col: int) -> bool:
        """
        检查在(row, col)位置放置皇后是否安全。
        
        由于我们按行放置皇后，只需检查列和对角线冲突。
        
        Args:
            board: 当前棋盘状态，board[i]表示第i行皇后所在的列
            row: 要放置皇后的行
            col: 要放置皇后的列
            
        Returns:
            如果安全返回True，否则返回False
        """
        for i in range(row):
            # 检查列冲突
            if board[i] == col:
                return False
            # 检查对角线冲突（左上到右下）
            if board[i] - i == col - row:
                return False
            # 检查对角线冲突（右上到左下）
            if board[i] + i == col + row:
                return False
        return True
    
    def _backtrack(self, board: List[int], row: int) -> None:
        """
        回溯算法核心函数。
        
        递归地在每一行尝试放置皇后，找到所有有效解。
        
        Args:
            board: 当前棋盘状态
            row: 当前处理的行
        """
        # 如果所有行都已放置皇后，找到一个解
        if row == self.n:
            self.solutions.append(board[:])  # 复制当前解
            return
        
        # 尝试在当前行的每一列放置皇后
        for col in range(self.n):
            if self._is_safe(board, row, col):
                # 放置皇后
                board[row] = col
                # 递归处理下一行
                self._backtrack(board, row + 1)
                # 回溯：移除皇后（这里通过覆盖实现）
    
    def solve(self) -> List[List[int]]:
        """
        求解N皇后问题。
        
        Returns:
            所有解的列表，每个解是一个长度为n的列表，
            解[i]表示第i行皇后所在的列位置（0-indexed）
        """
        self.solutions = []  # 清空之前的解
        board = [-1] * self.n  # 初始化棋盘，-1表示未放置皇后
        self._backtrack(board, 0)
        return self.solutions
    
    def get_solution_count(self) -> int:
        """
        获取解的数量。
        
        Returns:
            解的总数
        """
        return len(self.solutions)
    
    def print_solution(self, solution_index: int = 0) -> str:
        """
        以字符串形式打印指定解。
        
        Args:
            solution_index: 解的索引
            
        Returns:
            棋盘的字符串表示，Q表示皇后，.表示空位
            
        Raises:
            IndexError: 如果solution_index超出范围
        """
        if not self.solutions:
            self.solve()
        
        if solution_index < 0 or solution_index >= len(self.solutions):
            raise IndexError(f"解索引{solution_index}超出范围[0, {len(self.solutions)})")
        
        solution = self.solutions[solution_index]
        lines = []
        for row in range(self.n):
            line = ""
            for col in range(self.n):
                if solution[row] == col:
                    line += "Q "
                else:
                    line += ". "
            lines.append(line.strip())
        return "\n".join(lines)


def solve_n_queens(n: int) -> List[List[int]]:
    """
    求解N皇后问题的便捷函数。
    
    Args:
        n: 棋盘大小和皇后数量
        
    Returns:
        所有解的列表
        
    Example:
        >>> solutions = solve_n_queens(4)
        >>> len(solutions)
        2
    """
    solver = NQueensSolver(n)
    return solver.solve()


if __name__ == "__main__":
    # 示例：求解4皇后问题并打印所有解
    print("=" * 40)
    print("4皇后问题求解")
    print("=" * 40)
    solver = NQueensSolver(4)
    solutions = solver.solve()
    print(f"解的数量: {len(solutions)}")
    for i, sol in enumerate(solutions):
        print(f"\n解 {i + 1}:")
        print(solver.print_solution(i))
    
    print("\n" + "=" * 40)
    print("8皇后问题求解")
    print("=" * 40)
    solver8 = NQueensSolver(8)
    solutions8 = solver8.solve()
    print(f"解的数量: {len(solutions8)}")
    print("\n第一个解:")
    print(solver8.print_solution(0))
