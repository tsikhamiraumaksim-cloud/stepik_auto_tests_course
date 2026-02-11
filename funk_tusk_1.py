

def modify_list(l):
    extra_lst = l[:]
    for i in l:
        if i % 2 != 0:
            extra_lst.remove(i)

    for i, item in enumerate(extra_lst):
        extra_lst[i] = item//2
    return extra_lst


lst = [1, 2, 3, 4, 5, 6]
print(lst) # fsfsf
print(modify_list(lst))  # None
print(lst)               # [1, 2, 3]
modify_list(lst)
print(lst)               # [1]

lst = [10, 5, 8, 3]
modify_list(lst)
print(lst)               # [5, 4]