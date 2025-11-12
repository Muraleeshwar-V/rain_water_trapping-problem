def trap_water(height):                        #created a function that holds all parameters
    left = 0
    right = len(height) - 1
    left_max = 0
    right_max = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1

    return water

height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]      #default sample input 
result = trap_water(height)                  # function call 
print("Total trapped water:", result)        # printed the result as total trapped water
