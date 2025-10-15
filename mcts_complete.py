import math
import random
import copy

class MCTSNode:
    def __init__(self, board, parent, move, player):
        self.board = board
        self.parent = parent
        self.move = move
        self.player = player
        self.children = []
        self.accum_reward = 0
        self.visits = 0
        self.unvisited_moves = None
    # this node will be used to store all the information that we need for Monte-Carlo Tree Search

def ucb(node, C = 1.414, parent_visits = None):
    # implement the UCB1 function
    # C is the hyperparameter for the UCB1 function
    # parent_visits is the total visits of the parent node
    if (node.visits == 0):
        # avoid the problem of invalid division
        return float('inf')  # return inf to ensure prioritized visit
    
    # Use parent visits if provided, otherwise use node's visits as fallback
    if parent_visits is None:
        parent_visits = max(1, node.visits)  # Ensure at least 1 to avoid log(0)
    
    exploitation = node.accum_reward / node.visits
    exploration = C * math.sqrt(math.log(parent_visits) / node.visits)
    return exploitation + exploration

# next we implement the four steps of MCTS in the following part

def select(node):
    # here we implement the selection function, which is dependent on the UCB function
    while (node.unvisited_moves is not None and len(node.unvisited_moves) == 0) and len(node.children) > 0:
        # this is the condition when there are no unvisited node, and this is not a leaf
        # Use parent node's visits for UCB calculation
        node = max(node.children, key=lambda child: ucb(child, parent_visits=node.visits))
        # recursively go down until we find a key satisfying our requirement
    return node

def expand(node, board, player_color):
    # here we need to expand a node that has never been visitied
    if node.unvisited_moves is not None and len(node.unvisited_moves) > 0:
        # Use a smarter selection strategy instead of random choice
        move = select_best_move(node.unvisited_moves, board, player_color)
        node.unvisited_moves.remove(move)

        new_board = copy.deepcopy(board)
        # we need to deepcopy the board to avoid changing the original board
        new_board._move(move, player_color)
        # select the expanded node

        if player_color == "X":
            new_player = "O"
        else:
            new_player = "X"
        # reset the player's color
        child_node = MCTSNode(new_board, parent=node, move=move, player=new_player)
        # 初始化子节点的未访问移动
        child_node.unvisited_moves = list(new_board.get_legal_actions(new_player))
        # we can take the next choice and get the child_node
        node.children.append(child_node)
        return child_node
    return node
    # if there are no unvisited moves, then we should directly return the current node

def select_best_move(moves, board, player_color):
    """Select the best move based on simple heuristics"""
    if not moves:
        return None
    
    # Simple heuristic: prioritize corners and edges
    corners = ['A1', 'A8', 'H1', 'H8']
    edges = []
    
    # Collect edge positions (not corners)
    for move in moves:
        if move in corners:
            return move  # Always prioritize corners
        if move[0] in 'AH' or move[1] in '18':
            edges.append(move)
    
    # If no corners, prefer edges
    if edges:
        return random.choice(edges)
    
    # Otherwise, choose randomly
    return random.choice(moves)

def simulate(board, player_color):
    temp_board = copy.deepcopy(board)
    current_color = player_color
    move_count = 0
    max_moves = 60  # Limit simulation depth to prevent infinite loops
    
    while move_count < max_moves:
        # we need to simulate the game until its end
        legal_moves = list(temp_board.get_legal_actions(current_color))
        if (len(legal_moves) == 0):
            opponent_legal = list(temp_board.get_legal_actions("O" if current_color == "X" else "X"))
            if len(opponent_legal) == 0:
                winner, _ = temp_board.get_winner()
                return winner
            else:
                current_color = "O" if current_color == "X" else "X"
                continue
            # explore until the last step when there are no other choices
        
        # Use smarter simulation strategy
        move = select_best_move(legal_moves, temp_board, current_color)
        temp_board._move(move, current_color)
        current_color = "O" if current_color == "X" else "X"
        move_count += 1
    
    # If we reach max moves, determine winner based on piece count
    winner, _ = temp_board.get_winner()
    return winner

def backpropagate(node, result, player_color):
    while node is not None:
        node.visits += 1
        # log the visit count
        if (node.player == "X" and result == 0) or (node.player == "O" and result == 1):
            node.accum_reward += 1
            # get the corresponding reward
        elif result == 2:  # when the result is draw
            node.accum_reward += 0.5  
        node = node.parent
        # recursively go up    


def mcts(root_board, player_color, iterations=1000):
    root_node = MCTSNode(root_board, None, None, player_color)
    # here we set the initial state for the chessboard
    root_node.unvisited_moves = list(root_board.get_legal_actions(player_color))
    # get all the unvisited moves from the get_legal_actions function
    
    # If no legal moves, return None
    if not root_node.unvisited_moves:
        return None
    
    for i in range(iterations):
        node = select(root_node)
        # this is the selection stage
        if node.unvisited_moves is not None and len(node.unvisited_moves) > 0:
            node = expand(node, node.board, node.player)

        result = simulate(node.board, node.player)
        # result is the winner

        backpropagate(node, result, player_color)

    # Choose the best child based on win rate, not just visits
    if not root_node.children:
        return None
    
    best_child = max(root_node.children, key=lambda c: c.accum_reward / max(1, c.visits))
    return best_child.move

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