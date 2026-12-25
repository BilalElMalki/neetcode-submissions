char_to_prime = {
    'a': 2, 'b': 3, 'c': 5, 'd': 7, 'e': 11, 'f': 13, 'g': 17,
    'h': 19, 'i': 23, 'j': 29, 'k': 31, 'l': 37, 'm': 41, 'n': 43,
    'o': 47, 'p': 53, 'q': 59, 'r': 61, 's': 67, 't': 71, 'u': 73,
    'v': 79, 'w': 83, 'x': 89, 'y': 97, 'z': 101
}

class Solution:
    def hash(self, word: str) -> int:
        sum_word = 1
        for c in word:
            sum_word *= char_to_prime[c]

        return sum_word

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_map = dict()
        for s in strs:
            h = self.hash(s)
            if word_map.get(h, False):
                word_map[h].append(s)
            else:
                word_map[h] = [s]
        return list(word_map.values())