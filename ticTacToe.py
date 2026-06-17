"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count = o_count = 0

    if terminal(board):
        return None

    for row in range(3):
        for element in range(3):
            if board[row][element] == "X":
                x_count += 1
            if board[row][element] == "O":
                o_count += 1

    if x_count > o_count:
        return O
    else:
        return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

    possible_actions = set()

    if terminal(board):
        return None

    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    current_player = player(board)
    new_board = copy.deepcopy(board)
    row = action[0]
    col = action[1]

    if not (0 <= row < 3 and 0 <= col < 3):
        raise ValueError("Invalid action: row or column out of bounds")
    if new_board[row][col] != EMPTY:
        raise ValueError("Invalid action: cell is not empty")

    if current_player == X:
        new_board[row][col] = X
    elif current_player == O:
        new_board[row][col] = O
    elif current_player is None:
        raise ValueError("Game is already over")
    else:
        raise ValueError("Game is over or invalid player")

    return new_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """

    wins = [[(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],
            [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],
            [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)]]

    for win in wins:
        row1 = win[0][0]
        col1 = win[0][1]
        row2 = win[1][0]
        col2 = win[1][1]
        row3 = win[2][0]
        col3 = win[2][1]

        if board[row1][col1] == board[row2][col2] == board[row3][col3] != EMPTY:
            winning_player = board[row1][col1]
            return winning_player
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True

    for row in board:
        if EMPTY in row:
            return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winning_player = winner(board)

    if winning_player == X:
        return 1

    elif winning_player == O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    current_player = player(board)

    if terminal(board):
        return None

    possible_actions = actions(board)

    if not possible_actions:
        return None

    if current_player == X:
        best_value = float('-inf')
        best_action = None
        for action in possible_actions:
            new_board = result(board, action)
            value = minimax_value(new_board)
            if value > best_value:
                best_value = value
                best_action = action
        return best_action

    elif current_player == O:
        best_value = float('inf')
        best_action = None
        for action in possible_actions:
            new_board = result(board, action)
            value = minimax_value(new_board)
            if value < best_value:
                best_value = value
                best_action = action
        return best_action

    else:
        return None

def minimax_value(board):
    """
    Returns the minimax value of the board state.
    """
    if terminal(board):
        return utility(board)

    current_player = player(board)
    possible_actions = actions(board)

    if current_player == X:
        best_value = float('-inf')
        for action in possible_actions:
            new_board = result(board, action)
            best_value = max(best_value, minimax_value(new_board))
        return best_value
    elif current_player == O:
        best_value = float('inf')
        for action in possible_actions:
            new_board = result(board, action)
            best_value = min(best_value, minimax_value(new_board))
        return best_value
    return 0
