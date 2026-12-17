# cook your dish here
t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    distinct = []
    for num in a:
        if not distinct or num!= distinct[-1]:
            distinct.append(num)
    print(len(distinct))
    print(*(distinct))