import time

#Maze 6x6 (1 = jalan, 0 = tembok, 2 = tujuan "E")
maze = [
    [1, 0, 0, 0, 0, 0],
    [1, 1, 1, 0, 1, 0],
    [0, 1, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 1, 0],
    [2, 1, 1, 1, 1, 1]
]

N = len(maze)

#Tandai jalur solusi dan visited
solution = [[0]*N for _ in range(N)]
visited = [[False]*N for _ in range(N)]

#Cari posisi tujuan (E)
def find_end():
    for i in range(N):
        for j in range(N):
            if maze[i][j] == 2:
                return i, j

end_x, end_y = find_end()

#Visualisasi
def print_maze(step):
    print(f"\nStep {step}")
    print("-"*30)
    for i in range(N):
        for j in range(N):
            if i == 0 and j == 0:
                print("A", end=" ")
            elif i == end_x and j == end_y:
                print("E", end=" ")
            elif solution[i][j] == 1:
                print("T", end=" ")
            elif maze[i][j] == 0:
                print("W", end=" ")
            else:
                print(".", end=" ")
        print()
    print("-"*30)
    time.sleep(0.8)

#Cek valid (tidak tembok & tidak mundur)
def is_safe(x, y):
    return (0 <= x < N and
            0 <= y < N and
            (maze[x][y] == 1 or maze[x][y] == 2) and
            not visited[x][y])

step = 0

def solve_maze(x, y):
    global step

    #Apakah sudah sampai tujuan?
    if (x, y) == (end_x, end_y):
        solution[x][y] = 1
        step += 1
        print_maze(step)
        print(">> Solusi ditemukan!")
        return True

    if is_safe(x, y):

        #Tandai posisi
        visited[x][y] = True
        solution[x][y] = 1

        step += 1
        print_maze(step)

        #Ambil arah (atas, kanan, kiri, bawah)
        moves = [(-1,0),(0,1),(0,-1),(1,0)]

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            #Cek masih ada jalan
            if is_safe(nx, ny):
                if solve_maze(nx, ny):
                    return True

        #BACKTRACK (buntu)
        solution[x][y] = 0
        visited[x][y] = False

        step += 1
        print_maze(step)

        return False

    return False

#Jika tidak ada solusi
if not solve_maze(0, 0):
    print(">> Tidak ada solusi")