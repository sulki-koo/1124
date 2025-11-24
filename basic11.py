def last_two_ele(num_list):
    '''
    마지막 원소가 그 전 원소보다 크면 빼기
    그 전 원소가 크면 마지막 원소 *2
    '''
    result = num_list[:]
    
    last = result[-1]
    before = result[-2]
    
    if last > before:
        result.append(last - before)
    else:
        result.append(last * 2)
    return result

# print(last_two_ele([2, 1, 6]))
# print(last_two_ele([5, 2, 1, 7, 5]))

def num_manual(n, control):
    '''
    w = n + 1 / s = n - 1 / d = n + 10 / a = n - 10
    '''
    moves = {"w": 1, "s": -1, "d": 10, "a": -10}
    result = n
    
    for cmd in control:
        result += moves[cmd]
        
    return result

# print(num_manual(0, "wsdawsdassw"))

def num_manual2(numLog):
    cmd = {1: "w", -1: "s", 10: "d", -10: "a"}
    result = ""
    
    for i in range(1, len(numLog)):
        diff = numLog[i] - numLog[i - 1]
        result += cmd[diff]
        
    return result

# print(num_manual2([0, 1, 0, 10, 0, 1, 0, 10, 0, -1, -2, -1]))

def seq_and_range_query(arr, queries):
    '''
    queries : 순서를 바꿀 idx
    '''
    for x, y in queries:
        arr[x], arr[y] = arr[y], arr[x]
    return arr

# print(seq_and_range_query([0, 1, 2, 3, 4], [[0, 3],[1, 2],[1, 4]]))

def seq_and_range_query2(arr, queries):
    '''
    queries : [s, e, k]
    s <= i <= e and i > k 중 가장 작은 값
    '''
    result = []
    
    for s, e, k in queries:
        temp = [arr[i] for i in range(s, e + 1) if arr[i] > k]
        if temp:
            result.append(min(temp))
        else:
            result.append(-1)
    return result
    
print(seq_and_range_query2([0, 1, 2, 4, 3], [[0, 4, 2],[0, 3, 2],[0, 2, 2]]))