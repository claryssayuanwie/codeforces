def solve():
    n, t = map(int, input().split())        # num of books + free time
    a = list(map(int, input().split()))     # time needed / book
  
    # use sliding window. let first_book be the first book in a window
    first_book = 0
    total_time = 0
    max_books = 0
    for current_book in range(n):
        total_time += a[current_book]
        # if invalid, remove first book:
        while total_time > t:
            total_time -= a[first_book]
            first_book +=1 
        window_len = current_book - first_book + 1
        max_books = max(max_books, window_len)
    print(max_books)
 
solve()
