# Image Smoother

# Program Description: An image smoother is a filter of the size 3 x 3 that can be applied to each cell of an image by rounding down the average of the cell and the eight surrounding cells (i.e., the average of the nine cells in the blue smoother). If one or more of the surrounding cells of a cell is not present, we do not consider it in the average (i.e., the average of the four cells in the red smoother).
# Given an m x n integer matrix img representing the grayscale of an image, return the image after applying the smoother on each cell of it.

# Input Format:
# - First line contains two integers m and n.
# - Next m lines contain n space-separated integers representing the image.

# Output Format:
# - Print the smoothed image matrix.
# - Each row should be printed on a new line with space-separated integers.

# Example 1:
# Input:
# 3 3
# 1 1 1
# 1 0 1
# 1 1 1

# Output:
# 0 0 0
# 0 0 0
# 0 0 0

# Example 2:
# Input:
# 3 3
# 100 200 100
# 200 50 200
# 100 200 100

# Output:
# 137 141 137
# 141 138 141
# 137 141 137


m, n = map(int, input().split())

img = []

for i in range(m):
    row = list(map(int, input().split()))
    img.append(row)

# Create a new matrix
result = [[0] * n for _ in range(m)]

# Visit every cell
for i in range(m):
    for j in range(n):

        total = 0
        count = 0

        # Visit the 3x3 neighbourhood
        for x in range(i - 1, i + 2):
            for y in range(j - 1, j + 2):

                # Check matrix boundaries
                if 0 <= x < m and 0 <= y < n:

                    total += img[x][y]
                    count += 1

        # Calculate floor average
        result[i][j] = total // count

# Print the resulting matrix
for row in result:
    print(*row)
