import pygame
import math

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    
    radius = 15
    mode = 'blue'
    # Инструменты: 'line', 'square', 'rect_tri', 'equi_tri', 'rhombus', 'eraser'
    tool = 'line' 
    points = []
    
    print("Управление фигурами:")
    print("Q - Квадрат (Square)")
    print("T - Прямоугольный треугольник (Right Triangle)")
    print("U - Равносторонний треугольник (Equilateral Triangle)")
    print("D - Ромб (Diamond/Rhombus)")
    print("L - Линия / E - Ластик")

    while True:
        pressed = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            if event.type == pygame.KEYDOWN:
                # Смена цвета
                if event.key == pygame.K_r: mode = 'red'
                elif event.key == pygame.K_g: mode = 'green'
                elif event.key == pygame.K_b: mode = 'blue'
                
                # ВЫБОР НОВЫХ ФИГУР
                elif event.key == pygame.K_l: tool = 'line'
                elif event.key == pygame.K_q: tool = 'square'
                elif event.key == pygame.K_t: tool = 'rect_tri'
                elif event.key == pygame.K_u: tool = 'equi_tri'
                elif event.key == pygame.K_d: tool = 'rhombus'
                elif event.key == pygame.K_e: tool = 'eraser'

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: radius = min(200, radius + 2)
                elif event.button == 3: radius = max(2, radius - 2)
            
            if pygame.mouse.get_pressed()[0]: # Рисуем при зажатой левой кнопке
                position = pygame.mouse.get_pos()
                points.append({
                    'pos': position,
                    'radius': radius,
                    'mode': mode,
                    'tool': tool
                })
                points = points[-1000:] # Храним последние 1000 действий
                
        screen.fill((0, 0, 0))
        
        for i in range(len(points)):
            p = points[i]
            color = get_color(p['mode'], i, len(points))
            x, y = p['pos']
            r = p['radius']
            
            if p['tool'] == 'line':
                pygame.draw.circle(screen, color, (x, y), r)
            
            elif p['tool'] == 'eraser':
                pygame.draw.circle(screen, (0, 0, 0), (x, y), r)

            # ЗАДАЧА: Нарисовать квадрат
            elif p['tool'] == 'square':
                pygame.draw.rect(screen, color, (x - r, y - r, r*2, r*2))

            # ЗАДАЧА: Прямоугольный треугольник (катеты равны r)
            elif p['tool'] == 'rect_tri':
                vertices = [(x, y - r), (x, y + r), (x + r*2, y + r)]
                pygame.draw.polygon(screen, color, vertices)

            # ЗАДАЧА: Равносторонний треугольник
            elif p['tool'] == 'equi_tri':
                # Вычисляем вершины через тригонометрию для точности
                v1 = (x, y - r)
                v2 = (x - r * math.sin(math.pi/3), y + r * math.cos(math.pi/3))
                v3 = (x + r * math.sin(math.pi/3), y + r * math.cos(math.pi/3))
                pygame.draw.polygon(screen, color, [v1, v2, v3])

            # ЗАДАЧА: Ромб
            elif p['tool'] == 'rhombus':
                vertices = [(x, y - r), (x + r, y), (x, y + r), (x - r, y)]
                pygame.draw.polygon(screen, color, vertices)
        
        pygame.display.flip()
        clock.tick(60)

def get_color(mode, index, total):
    intensity = int(255 * (index / total))
    if mode == 'blue': return (0, 0, intensity)
    elif mode == 'red': return (intensity, 0, 0)
    elif mode == 'green': return (0, intensity, 0)
    return (255, 255, 255)

if __name__ == '__main__':
    main()