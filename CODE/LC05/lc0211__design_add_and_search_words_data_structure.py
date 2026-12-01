# lc0211__design_add_and_search_words_data_structure.py
# Design a data structure that supports adding new words and finding if a string matches any previously added string.
# Implement the WordDictionary class:
#    WordDictionary() Initializes the object.
#    void addWord(word) Adds word to the data structure, it can be matched later.
#    bool search(word) Returns true if there is any string in the data structure that matches word or false otherwise. word may contain dots '.' where dots can be matched with any letter.

# LOAD:
# import sys;  import os;  sys.path.insert(0, os.getcwd());  from lc0211__design_add_and_search_words_data_structure import *

# RELOAD:
# import importlib;    import lc0211__design_add_and_search_words_data_structure;  importlib.reload(lc0211__design_add_and_search_words_data_structure);  from lc0211__design_add_and_search_words_data_structure import *

# The idea. The structure is trie. Upon '.' in search string try all available in the current node chars recursively.
# See: https://algo.monster/liteproblems/211


class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False
###
        

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
    ##

    def addWord(self, word: str) -> None:
        currNode = self.root
        for char in word:
            idx = ord(char) - ord('a')
            # ensure child for 'char' exists and move to it
            if ( currNode.children[idx] is None ):
                 currNode.children[idx] = TrieNode()
            currNode = currNode.children[idx]
        currNode.isEnd = True
    ##

    def search(self, word: str) -> bool:
        def search_recurse(substring: str, currNode: TrieNode) -> bool:
            for i in range(0, len(substring)):
                if ( substring[i] == '.' ):  # substring[i] is a wildcard
                    # try all available children recursively
                    for childNode in currNode.children:
                        if ( childNode is None ):
                            continue
                        if ( search_recurse(substring[i+1:], childNode) ):
                             return True
                    return False  # no valid path through any child
                else:  # substring[i] is a regular character, not wildcard
                    idx = ord(substring[i]) - ord('a')
                    if ( currNode.children[idx] is None ):
                        return False
                    currNode = currNode.children[idx]
            return (currNode.isEnd == True)
        ##
        
        return search_recurse(word, self.root)
    ##
###


def test__WordDictionary():
    content = ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
    wd = WordDictionary()
    for word in content:
        wd.addWord(word)

    tasks = [
        "ins",     # False
        "insert",  # True
        "in.ert",  # True
        "apple",   # False
        "..ple",   # False
        "Tri.",    # True
        "sea",     # False
        "search",  # True
    ]
    for word in tasks:
        print("=======================================")
        print(f"Input: {word}")
        resSearch = wd.search(word)
        print(f"Result: {resSearch}")
##

