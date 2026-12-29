"""String and hashing practice, questions 31–37, 41–43.

Run from the repository root: python dsa/strings.py
"""
from collections import Counter, defaultdict
import unittest


def reverse_string(text):
    """Return the reversed string. O(n) time and space."""
    return text[::-1]


def valid_palindrome(text):
    """Ignore punctuation and case; O(n) time, O(n) space."""
    normalized = ''.join(c.casefold() for c in text if c.isalnum())
    return normalized == normalized[::-1]


def valid_anagram(first, second):
    """Compare character frequencies. O(n+m) time and space."""
    return Counter(first) == Counter(second)


def group_anagrams(words):
    """Group using sorted character keys. O(n*k log k) time, O(n*k) space."""
    groups = defaultdict(list)
    for word in words:
        groups[''.join(sorted(word))].append(word)
    return list(groups.values())


def longest_common_prefix(words):
    """Return common prefix. O(total input characters) time, O(k) space."""
    if not words:
        return ''
    shortest = min(words, key=len)
    for i, ch in enumerate(shortest):
        if any(word[i] != ch for word in words):
            return shortest[:i]
    return shortest


def first_unique_character(text):
    """Return the first nonrepeated character's index, or -1. O(n) time/space."""
    counts = Counter(text)
    return next((i for i, c in enumerate(text) if counts[c] == 1), -1)


def longest_unique_substring(text):
    """Return length of longest distinct-character window. O(n) time/space."""
    last, left, best = {}, 0, 0
    for right, char in enumerate(text):
        left = max(left, last.get(char, -1) + 1)
        last[char] = right
        best = max(best, right - left + 1)
    return best


def compress_string(text):
    """Return run-length encoding, retaining count for runs longer than one.
    O(n) time and space. Empty input returns empty output.
    """
    if not text:
        return ''
    result, previous, count = [], text[0], 1
    for char in text[1:]:
        if char == previous:
            count += 1
        else:
            result.append(previous + (str(count) if count > 1 else ''))
            previous, count = char, 1
    result.append(previous + (str(count) if count > 1 else ''))
    return ''.join(result)


def reverse_words(text):
    """Normalize whitespace and reverse word order. O(n) time and space."""
    return ' '.join(reversed(text.split()))


def substring_search(text, pattern):
    """Naive first-match search. O(n*m) time, O(m) slicing space."""
    for i in range(len(text) - len(pattern) + 1):
        if text[i:i+len(pattern)] == pattern:
            return i
    return -1


class StringTests(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(reverse_string('abc'), 'cba')
        self.assertEqual(reverse_string(''), '')

    def test_palindrome(self):
        self.assertTrue(valid_palindrome('A man, a plan, a canal: Panama!'))
        self.assertTrue(valid_palindrome('...'))
        self.assertFalse(valid_palindrome('hello'))

    def test_anagram(self):
        self.assertTrue(valid_anagram('listen', 'silent'))
        self.assertFalse(valid_anagram('aab', 'abb'))
        self.assertTrue(valid_anagram('', ''))

    def test_group(self):
        self.assertEqual(group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']),
                         [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']])
        self.assertEqual(group_anagrams([]), [])

    def test_prefix(self):
        self.assertEqual(longest_common_prefix(['flower', 'flow', 'flight']), 'fl')
        self.assertEqual(longest_common_prefix(['a', 'b']), '')
        self.assertEqual(longest_common_prefix([]), '')

    def test_unique_char(self):
        self.assertEqual(first_unique_character('loveleetcode'), 2)
        self.assertEqual(first_unique_character('aabb'), -1)
        self.assertEqual(first_unique_character(''), -1)

    def test_window(self):
        for text, expected in [('abcabcbb', 3), ('abba', 2), ('bbbbb', 1), ('', 0)]:
            with self.subTest(text=text):
                self.assertEqual(longest_unique_substring(text), expected)

    def test_compression(self):
        self.assertEqual(compress_string('aaabbc'), 'a3b2c')
        self.assertEqual(compress_string('aaaaaaaaaaaa'), 'a12')
        self.assertEqual(compress_string(''), '')

    def test_words(self):
        self.assertEqual(reverse_words('  hello   world '), 'world hello')
        self.assertEqual(reverse_words('  '), '')

    def test_search(self):
        for text, pattern in [('mississippi', 'issip'), ('aaaaa', 'bba'),
                              ('abc', ''), ('', ''), ('a', 'abc')]:
            self.assertEqual(substring_search(text, pattern), text.find(pattern))


if __name__ == '__main__':
    unittest.main()
