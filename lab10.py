# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens):
    # Outline (write your plan here first):
    # Restate: Evaluate a list of RPN tokens +, -, *, /, integers and return an int.
    # Example: ["2","1","+","3","*"] push 2, 1 -> "+" pops 1, 2 push 3  push 3 "*" 9.
    # Approach: Use a list as a stack. Loop through tokens: if it's a number, convert to int and push; if it's an operator, pop b then a, compute (int(a / b) for division to truncate
    # toward zero, and push back. Return stack[0] at the end.
    stack = []

    for token in tokens:
        if token == "+":
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif token == "-":
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)
        elif token == "*":
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)
        elif token == "/":
            b = stack.pop()
            a = stack.pop()
            stack.append(int(a / b))
        else:
            stack.append(int(token))

    return stack[0]


def decode_string(s):
    # Outline:
    # Restate: Expand strings encoded as k[encoded] (with possible nested brackets).
    # Example: "3[a2[c]]" -> 2[c] = "cc" -> a2[c] = "acc" -> 3 * "acc" = "accaccacc".
    # Approach: Track curr_str and curr_num while scanning s. On a digit, update
    # curr_num to handle multi-digit k. On '[', push (curr_str, curr_num) to stack
    # and reset both. On ']', pop prev_str, count and set curr_str = prev_str + curr_str * count.
    # On a letter, append it to curr_str. Return curr_str.
    stack = []
    curr_str = ""
    curr_num = 0

    for ch in s:
        if ch.isdigit():
            curr_num = curr_num * 10 + int(ch)
        elif ch == "[":
            stack.append((curr_str, curr_num))
            curr_str = ""
            curr_num = 0
        elif ch == "]":
            prev_str, count = stack.pop()
            curr_str = prev_str + curr_str * count
        else:
            curr_str += ch

    return curr_str


def daily_temperatures(temps):
    # Outline:
    # Restate: For each day in temps, return how many days to wait for a warmer day (0 if none).
    # - Example: [30, 40, 50, 60] day 0 (30) waits 1 day for 40, day 1 waits 1, day 2 waits 1, day 3 waits 0 -> [1, 1, 1, 0].
    # - Approach: Keep a stack of day indices waiting for a warmer temperature. Create ans = 0 * len(temps).
    #   For each day i and temp: while stack is not empty and temp > temps[stack[-1]], pop prev_idx
    #   and set ans prev_idx = i - prev_idx. Then push i onto stack. Return ans.
    ans = [0] * len(temps)
    stack = []  # lưu index của các ngày đang chờ ngày nóng hơn

    for i in range(len(temps)):
        temp = temps[i]
        while len(stack) > 0 and temp > temps[stack[-1]]:
            prev_day = stack.pop()
            ans[prev_day] = i - prev_day
        stack.append(i)

    return ans


def num_islands(grid):   # Part 4 - stretch (optional)
    # Outline:
    #Restate: Count connected groups of "1"s (up/down/left/right, not diagonal) in grid.
    #Example: ["11000","11000","00100","00011"] -> 3 islands.
    #Approach: Loop through all cells (r, c). When finding an unvisited "1", increment count by 1 and use a list as a queue to explore connected "1"s in 4 directions, marking them visited.
    #Return count
    if len(grid) == 0 or len(grid[0]) == 0:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    visited = []
    for _ in range(rows):
        visited.append([False] * cols)

    count = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and not visited[r][c]:
                count = count + 1
                queue = [(r, c)]
                visited[r][c] = True

                while len(queue) > 0:
                    curr_r, curr_c = queue.pop(0)
                    for dr, dc in directions:
                        nr = curr_r + dr
                        nc = curr_c + dc
                        if 0 <= nr < rows and 0 <= nc < cols:
                            if grid[nr][nc] == "1" and not visited[nr][nc]:
                                visited[nr][nc] = True
                                queue.append((nr, nc))

    return count


def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    # print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    pass


if __name__ == "__main__":
    main()
