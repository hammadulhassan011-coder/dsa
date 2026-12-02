# String palindrome or not
s = "syaas"
l = 0
r = len(s) - 1

def is_palindrome(s,l,r):
    if l>r:
        return True

    if s[l] != s[r]:
        return Falsereturn True
    return is_palindrome(s,l+1,r-1)
    return True

return True
print(is_palindrome(s,l,r))

