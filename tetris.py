import sys
from collections import deque

def debug_print(*args):
    print(*args, file=sys.stderr)

def find_connected_components(grid, width, height):
    visited = [[False] * width for _ in range(height)]
    components = []
    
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
                debug_print(f"Знайдено компоненту з {len(component)} частин: {component}")
    
    return components

def main():
    debug_print("=== Старт програми ===")
    
    if len(sys.argv) != 2:
        debug_print("Помилка: немає аргументів")
        print("ERROR")
        return
    
    try:
        with open(sys.argv[1], 'r') as f:
            lines = [line.rstrip() for line in f]
        
        debug_print(f"Прочитано {len(lines)} рядків")
        if len(lines) > 0:
            debug_print(f"Перший рядок: '{lines[0]}'")
        
        if len(lines) < 2:
            debug_print("Помилка: замало рядків")
            print("ERROR")
            return
        
        height, width = map(int, lines[0].split())
        debug_print(f"Розміри: висота={height}, ширина={width}")
        
        if width <= 0 or height <= 0:
            debug_print("Помилка: недодатні розміри")
            print("ERROR")
            return
        
        if len(lines) < height + 1:
            debug_print(f"Помилка: замало рядків, очікувалось мінімум {height+1}, отримано {len(lines)}")
            print("ERROR")
            return
        
        if len(lines) > height + 1:
            debug_print(f"Увага: зайві рядки у файлі, буде використано тільки перші {height+1}")
            lines = lines[:height + 1]
        
        grid = []
        for i in range(1, height + 1):
            row = lines[i]
            debug_print(f"Рядок {i-1}: '{row}' (довжина={len(row)}, очікувалось {width})")
            if len(row) != width:
                debug_print(f"Помилка: неправильна довжина рядка")
                print("ERROR")
                return
            grid.append(list(row))
        
        for y in range(height):
            for x in range(width):
                if grid[y][x] not in ['.', 'p', '#']:
                    debug_print(f"Помилка: недопустимий символ '{grid[y][x]}' на ({x},{y})")
                    print("ERROR")
                    return
        
        components = find_connected_components(grid, width, height)
        debug_print(f"Знайдено {len(components)} компонент")
        
        if not components:
            debug_print("Помилка: немає фігур")
            print("ERROR")
            return
        
        components.sort(key=lambda comp: -max(y for x, y in comp))
        
        for comp_idx, component in enumerate(components):
            debug_print(f"Обробляємо компоненту {comp_idx} з {len(component)} частин")
            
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
                    debug_print(f"  Компонента {comp_idx} рухається вниз")
                    
                    for x, y in component:
                        grid[y][x] = '.'
                    
                    new_component = []
                    for x, y in component:
                        new_y = y + 1
                        grid[new_y][x] = 'p'
                        new_component.append((x, new_y))
                    
                    component = new_component
        
        debug_print("Результат:")
        for row in grid:
            debug_print(''.join(row))
        
        # Вивід
        for row in grid:
            print(''.join(row))
    
    except FileNotFoundError:
        debug_print(f"Помилка: файл не знайдено - {sys.argv[1]}")
        print("ERROR")
    except ValueError as e:
        debug_print(f"Помилка значення: {e}")
        print("ERROR")
    except Exception as e:
        debug_print(f"Неочікувана помилка: {e}")
        print("ERROR")

if __name__ == "__main__":
    main()