arr=[5, 10, 75, 35, 83, 20, 15]
n=len(arr)

for i in range(n):
    for j in range(n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1]=arr[j+1], arr[j]

print(arr)
