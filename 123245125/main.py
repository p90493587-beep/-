def shell_sort(arr):
    n = len(arr)  
    gap = n // 2  

    
    while gap > 0:
        
      
        for i in range(gap, n):
            
            
            temp = arr[i]
            
        
            j = i
            
         
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]  
                j -= gap  


            arr[j] = temp
        
  
        gap //= 2

my_list = [22, 7, 2, 91, 15, 3]


print(f"Массив до сортировки: {my_list}")

shell_sort(my_list)

print(f"Массив после сортировки Шелла: {my_list}")

