def recurcive_search(num_list, mem_min=None, mem_max=None):
    num_list = list(num_list)
    if mem_min is None or mem_max is None:
        return recurcive_search(num_list[1:], num_list[0], num_list[0])

    if not num_list:
        return (mem_min, mem_max)
    if mem_min > num_list[0]:
        mem_min = num_list[0]

    if mem_max < num_list[0]:
        mem_max = num_list[0]
    return recurcive_search(num_list[1:], mem_min, mem_max)


print(recurcive_search(
    (9, 7, 12, -9, 7, -31, 8, -11, 0, 7, 26, 8, -5, 1, 3, 31)))
