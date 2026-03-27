import queue 


def solve (givenNums,k):
    elements = queue.Queue()
    for i in range(k):
        elements.put(givenNums[i])

    start = 0
    end = k - 1

    ans = []
    if elements.empty():
        ans.append(0)
    else:
        ans.append(elements.queue[0])

    while end < len(givenNums) - 1:
        if givenNums[start]<0:
            elements.get()
        start += 1
        end += 1
        if givenNums[end]<0:
            elements.put(givenNums[end])

        if elements.empty():
            ans.append(0)
        else:
            ans.append(elements.queue[0])

    return ans

givenNums = [12, -1, -7, 8, -15, 30, 16, 28]
k = 3
print(solve(givenNums, k))

