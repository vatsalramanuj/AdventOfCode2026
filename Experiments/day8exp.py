import matplotlib.pyplot as plt
import numpy as np

def iterate_string(s, n):
    substring = s[n:2*n]
    return s + substring[::-1]

s = "12345678"
n = 1
while n < 10:
    s = iterate_string(s, n)
    n += 1

# for i in range(len(s)):
#     n = int(s[i])
#     plt.scatter(i, n, color=plt.cm.viridis(n/9), s=100)
# plt.show()

