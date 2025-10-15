from mcts_optimized import mcts

class AIPlayer:
    """
    AI 玩家
    """

    def __init__(self, color):
        """
        玩家初始化
        :param color: 下棋方，'X' - 黑棋，'O' - 白棋
        """

        self.color = color

    def get_move(self, board):
        """
        根据当前棋盘状态获取最佳落子位置
        :param board: 棋盘
        :return: action 最佳落子位置, e.g. 'A1'
        """
        if self.color == 'X':
            player_name = '黑棋'
        else:
            player_name = '白棋'
        print("请等一会，对方 {}-{} 正在思考中...".format(player_name, self.color))

        # -----------------请实现你的算法代码--------------------------------------
        action = self.mcts_search(board)
        # ------------------------------------------------------------------------
        return action
    
    def mcts_search(self, board, iterations=1000):
        # Adjust iterations based on game stage - more iterations in middle game
        legal_moves = list(board.get_legal_actions(self.color))
        
        # Early game or end game - use fewer iterations for speed
        if len(legal_moves) > 10 or len(legal_moves) < 4:
            iterations = min(500, iterations)
        # Middle game - use more iterations for better decisions
        else:
            iterations = min(1500, iterations)
            
        return mcts(board, self.color, iterations)