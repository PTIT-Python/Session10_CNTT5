def main():
    numbers = [45, 12, 87, 34, 91, 56, 23, 78, 11, 69, 4, 38, 95, 27, 62, 15, 83, 50, 7, 41]
    
    # Dùng thuật toán Bubble Sort
    # for i in range(len(numbers)):
    #     print(i)
    #     is_array_sorted = True
    #     for j in range(len(numbers) - 1 - i):
    #         if numbers[j] > numbers[j + 1]:
    #             temp = numbers[j]
    #             numbers[j] = numbers[j + 1]
    #             numbers[j + 1] = temp
    #             is_array_sorted = False
        
    #     if is_array_sorted:
    #         break
        
    # Insertion Sort
    for i in range(1, len(numbers)):
        item = numbers[i]
        insert_index = i
        for j in range(i, 0, -1):
            if item >= numbers[j - 1]:
                break
            
            insert_index -= 1
            numbers[j] = numbers[j - 1]
            
        numbers[insert_index] = item
    print(numbers)

if __name__ == "__main__":
    main()
