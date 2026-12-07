def lengthOfLongestSubstring(s):
    window = set()
    max_win_len = 0
    start = 0
    for i in range(len(s)):
        while s[i] in window :
            window.remove(s[start])
            start += 1
        window.add(s[i])
        current_win_len = len (s[start : i+1])
        if current_win_len > max_win_len :
            max_win_len = current_win_len
    return max_win_len
        
        
print(lengthOfLongestSubstring("abcabcbb"))   # expect 3
print(lengthOfLongestSubstring("bbbbb"))       # expect 1
print(lengthOfLongestSubstring("pwwkew"))      # expect 3
print(lengthOfLongestSubstring(""))             # expect 0 — worth checking this edge case too


