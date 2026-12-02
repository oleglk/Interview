# lc0212__word_search_2.py
# Given an m x n board of characters and a list of strings words, return all words on the board.
# Each word must be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once in a word.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0212__word_search_2 import *

# RELOAD:
# import importlib;    import lc0212__word_search_2;  importlib.reload(lc0212__word_search_2);  from lc0212__word_search_2 import *

# The idea: for each word run DFS from all locations of the word's 1st char.
# See: https://neetcode.io/solutions/word-search-ii

def word_search_2(board: list[list[str]], words: list[str]) -> list[str]:
    nRows = len(board)
    nCols = len(board[0])
    foundWords = []

    def word_search_dfs(row: int, col: int, i: int) -> bool:
        """Search for current 'word' starting from index 'i'"""
        if ( i == len(word) ):
            return True   # the whole 'word' matched
        if ( (row < 0) or (col < 0) or (row >= nRows) or (col >= nCols) ):
            return False  # out of bounds
        if ( board[row][col] != word[i] ):
            return False  # other than 'word[i]' character in the current cell
        # mark "visited" and check continuation in 4 adjacent cells
        board[row][col] = '*'  # to prevent double-use
        ret = \
            word_search_dfs(row+1, col, i+1) or \
            word_search_dfs(row, col+1, i+1) or \
            word_search_dfs(row-1, col, i+1) or \
            word_search_dfs(row, col-1, i+1)
        board[row][col] = word[i]  # restore for subsequent searches
        return ret
    ##

    for word in words:
        wordFound = False  # a flag to command exiting external loop
        for row in range(0, nRows):
            if ( wordFound ):
                break  # move to the next word
            for col in range(0, nCols):
                if ( board[row][col] != word[0] ):
                    continue  # current word cannot start here
                if ( word_search_dfs(row, col, 0) ):
                    foundWords.append(word)
                    wordFound = True
                    break
    return foundWords
##


def test__word_search_2():
    tasks = [
        [[["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], ["oath","pea","eat","rain"]],
        [[["a","b"],["c","d"]], ["abcb"]]
    ]
    for board, words in tasks:
        print("===============================================")
        print(f"Board = {board}, Words = {words}")
        res = word_search_2(board, words)
        print(f"Result: {res}")
##

