x = []
lst = [[0] * 3 for _ in range(3)]
i = 0
while True:
    x = input()
    if x != "end":
        if i != 3:
            values = list(map(int, x.split()))
            for j in range(min(3, len(values))):
                lst[i][j] = values[j]
    else:
        break
    i += 1

lst_out = [[0] * 3 for _ in range(3)]

for i in range(len(lst)):
    for j in range(len(lst[i])):
        rows = len(lst)
        cols = len(lst[0])

        lst_out[i][j] = (
                lst[(i - 1) % rows][j] +
                lst[(i + 1) % rows][j] +
                lst[i][(j - 1) % cols] +
                lst[i][(j + 1) % cols]
        )
for i in lst_out:
    print(i)

