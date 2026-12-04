
def selection_sort(lst: list):
    for i in range(len(lst) - 1):
        m = i
        for j in range(i + 1, len(lst)):
            if lst[j] < lst[m]:
                m = j
        lst[i], lst[m] = lst[m], lst[i]
    return lst

if __name__ == "__main__":
    lst = [7, 3, 9, 2, 6, 4]
    print(selection_sort(lst))