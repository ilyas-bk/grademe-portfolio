def mirror_rows(grid: list[list[int]]) -> list[list[int]]:
    temp_grid = grid[:]
    for i in range(len(grid)):
        temp = grid[i][:]
        temp_grid[i] = temp[::-1]
    return temp_grid


