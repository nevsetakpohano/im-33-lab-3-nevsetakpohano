import sys
from collections import deque

def find_connected_components(grid, width, height):
    visited = [[False] * width for _ in range(height)]
    components = []
# Перевірка гітхабу
    for y in range(height):
        for x in range(width):
            if grid[y][x] == 'p' and not visited[y][x]:
                component = []
                queue = deque([(x, y)])
                
                while queue:
                    cx, cy = queue.popleft()
                    if visited[cy][cx]:
                        continue
                    
                    visited[cy][cx] = True
                    component.append((cx, cy))
                    
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < width and 0 <= ny < height:
                            if grid[ny][nx] == 'p' and not visited[ny][nx]:
                                queue.append((nx, ny))
                
                components.append(component)
    
    return components

def main():
    if len(sys.argv) != 2:
        print("ERROR")
        return
    
    try:
        with open(sys.argv[1], 'r') as f:
            lines = [line.rstrip() for line in f]
        
        if len(lines) < 2:
            print("ERROR")
            return
        
        height, width = map(int, lines[0].split())
        
        if width <= 0 or height <= 0:
            print("ERROR")
            return
        
        if len(lines) < height + 1:
            print("ERROR")
            return
        
        if len(lines) > height + 1:
            lines = lines[:height + 1]
        
        grid = []
        for i in range(1, height + 1):
            row = lines[i]
            if len(row) != width:
                print("ERROR")
                return
            grid.append(list(row))
        
        for y in range(height):
            for x in range(width):
                if grid[y][x] not in ['.', 'p', '#']:
                    print("ERROR")
                    return
        
        components = find_connected_components(grid, width, height)
        
        if not components:
            print("ERROR")
            return
        
        components.sort(key=lambda comp: -max(y for x, y in comp))
        
        for comp_idx, component in enumerate(components):
            moved = True
            while moved:
                moved = False
                
                can_fall = True
                for x, y in component:
                    new_y = y + 1
                    if new_y >= height:
                        can_fall = False
                        break
                    if grid[new_y][x] == '#':
                        can_fall = False
                        break
                    if grid[new_y][x] == 'p' and (x, new_y) not in component:
                        can_fall = False
                        break
                
                if can_fall:
                    moved = True
                    
                    for x, y in component:
                        grid[y][x] = '.'
                    
                    new_component = []
                    for x, y in component:
                        new_y = y + 1
                        grid[new_y][x] = 'p'
                        new_component.append((x, new_y))
                    
                    component = new_component
        
        for row in grid:
            print(''.join(row))
    
    except FileNotFoundError:
        print("ERROR")
    except ValueError:
        print("ERROR")
    except Exception:
        print("ERROR")

if __name__ == "__main__":
    main()