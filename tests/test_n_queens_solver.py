"""
N皇后求解器的单元测试。

使用pytest框架测试NQueensSolver类的功能。
"""

import pytest
from src.n_queens_solver import NQueensSolver, solve_n_queens


class TestNQueensSolver:
    """NQueensSolver类的测试用例。"""
    
    def test_n1_has_one_solution(self):
        """测试N=1时有1个解。"""
        solver = NQueensSolver(1)
        solutions = solver.solve()
        assert len(solutions) == 1
        assert solutions[0] == [0]
    
    def test_n2_has_no_solution(self):
        """测试N=2时无解。"""
        solver = NQueensSolver(2)
        solutions = solver.solve()
        assert len(solutions) == 0
    
    def test_n3_has_no_solution(self):
        """测试N=3时无解。"""
        solver = NQueensSolver(3)
        solutions = solver.solve()
        assert len(solutions) == 0
    
    def test_n4_has_two_solutions(self):
        """
        测试N=4时有2个解。
        
        这是题目要求验证的关键测试用例。
        """
        solver = NQueensSolver(4)
        solutions = solver.solve()
        assert len(solutions) == 2
        
        # 验证解的有效性：每个解应该有4个皇后
        for sol in solutions:
            assert len(sol) == 4
            # 验证没有重复的列
            assert len(set(sol)) == 4
    
    def test_n5_has_ten_solutions(self):
        """测试N=5时有10个解。"""
        solver = NQueensSolver(5)
        solutions = solver.solve()
        assert len(solutions) == 10
    
    def test_n6_has_four_solutions(self):
        """测试N=6时有4个解。"""
        solver = NQueensSolver(6)
        solutions = solver.solve()
        assert len(solutions) == 4
    
    def test_n7_has_forty_solutions(self):
        """测试N=7时有40个解。"""
        solver = NQueensSolver(7)
        solutions = solver.solve()
        assert len(solutions) == 40
    
    def test_n8_has_ninety_two_solutions(self):
        """
        测试N=8时有92个解。
        
        这是题目要求验证的关键测试用例。
        8皇后问题是经典问题，已知有92个解。
        """
        solver = NQueensSolver(8)
        solutions = solver.solve()
        assert len(solutions) == 92
        
        # 验证解的有效性
        for sol in solutions:
            assert len(sol) == 8
            assert len(set(sol)) == 8  # 没有列冲突
    
    def test_solution_validity(self):
        """
        测试解的有效性。
        
        验证每个解都满足N皇后问题的约束条件：
        1. 每行恰好一个皇后
        2. 每列恰好一个皇后
        3. 对角线上没有冲突
        """
        solver = NQueensSolver(8)
        solutions = solver.solve()
        
        for sol in solutions:
            # 检查行约束（通过解的格式保证）
            assert len(sol) == 8
            
            # 检查列约束
            assert len(set(sol)) == 8
            
            # 检查对角线约束
            for i in range(8):
                for j in range(i + 1, 8):
                    # 检查是否在同一对角线
                    # 主对角线：row - col 相同
                    # 副对角线：row + col 相同
                    assert abs(i - j) != abs(sol[i] - sol[j]), \
                        f"对角线冲突: 位置({i},{sol[i]})和({j},{sol[j]})"
    
    def test_get_solution_count(self):
        """测试get_solution_count方法。"""
        solver = NQueensSolver(4)
        solver.solve()
        assert solver.get_solution_count() == 2
    
    def test_print_solution(self):
        """测试print_solution方法。"""
        solver = NQueensSolver(4)
        solver.solve()
        
        # 测试打印第一个解
        output = solver.print_solution(0)
        assert "Q" in output
        assert "." in output
        assert len(output.split("\n")) == 4
        
        # 测试打印第二个解
        output = solver.print_solution(1)
        assert "Q" in output
        assert "." in output
    
    def test_print_solution_index_error(self):
        """测试print_solution的索引越界错误。"""
        solver = NQueensSolver(4)
        solver.solve()
        
        with pytest.raises(IndexError):
            solver.print_solution(10)  # 超出范围
        
        with pytest.raises(IndexError):
            solver.print_solution(-1)  # 负数索引
    
    def test_invalid_n_zero(self):
        """测试n=0时抛出异常。"""
        with pytest.raises(ValueError):
            NQueensSolver(0)
    
    def test_invalid_n_negative(self):
        """测试负数n时抛出异常。"""
        with pytest.raises(ValueError):
            NQueensSolver(-1)
    
    def test_invalid_n_non_integer(self):
        """测试非整数n时抛出异常。"""
        with pytest.raises(ValueError):
            NQueensSolver(3.5)


class TestSolveNQueensFunction:
    """solve_n_queens便捷函数的测试用例。"""
    
    def test_solve_n_queens_n4(self):
        """测试便捷函数N=4。"""
        solutions = solve_n_queens(4)
        assert len(solutions) == 2
    
    def test_solve_n_queens_n8(self):
        """测试便捷函数N=8。"""
        solutions = solve_n_queens(8)
        assert len(solutions) == 92


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
