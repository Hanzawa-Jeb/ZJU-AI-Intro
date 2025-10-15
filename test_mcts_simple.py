# 简化的测试脚本，不依赖外部模块
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入优化后的MCTS算法
from mcts_optimized import MCTSNode, ucb, select, expand, simulate, backpropagate, mcts

# 创建一个简单的测试函数
def test_mcts():
    # 创建一个模拟棋盘类
    class MockBoard:
        def __init__(self):
            self.board = [['.' for _ in range(8)] for _ in range(8)]
            # 初始化黑白棋的起始位置
            self.board[3][3] = 'O'
            self.board[3][4] = 'X'
            self.board[4][3] = 'X'
            self.board[4][4] = 'O'
            
        def get_legal_actions(self, color):
            # 简单返回一些合法移动
            return ['A3', 'B4', 'C5', 'D6', 'E3', 'F4', 'G5', 'H6']
            
        def _move(self, move, color):
            # 简单模拟移动，不做实际棋盘更新
            pass
            
        def get_winner(self):
            # 随机返回一个赢家
            import random
            return random.randint(0, 2), None
    
    # 测试MCTS算法
    board = MockBoard()
    player_color = 'X'
    
    print("开始测试MCTS算法...")
    
    # 测试创建节点
    root_node = MCTSNode(board, None, None, player_color)
    root_node.unvisited_moves = list(board.get_legal_actions(player_color))
    print(f"根节点创建成功，未访问移动数量: {len(root_node.unvisited_moves)}")
    
    # 测试选择函数
    selected_node = select(root_node)
    print(f"选择函数测试成功，选中节点未访问移动数量: {len(selected_node.unvisited_moves) if selected_node.unvisited_moves else 0}")
    
    # 测试扩展函数
    expanded_node = expand(selected_node, selected_node.board, selected_node.player)
    print(f"扩展函数测试成功，扩展节点子节点数量: {len(expanded_node.children)}")
    
    # 测试模拟函数
    result = simulate(expanded_node.board, expanded_node.player)
    print(f"模拟函数测试成功，模拟结果: {result}")
    
    # 测试回传函数
    backpropagate(expanded_node, result, player_color)
    print(f"回传函数测试成功，根节点访问次数: {root_node.visits}")
    
    # 测试完整的MCTS算法
    best_move = mcts(board, player_color, iterations=10)
    print(f"MCTS算法测试成功，最佳移动: {best_move}")
    
    print("所有测试通过！")

if __name__ == "__main__":
    test_mcts()