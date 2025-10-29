import pygame 
import settings as sett
from settings import screen, main_surface
import time
import copy

class Button:

    def __init__(self, homing_color, unhoming_color, size_x, size_y):
        self.homing_color = homing_color
        self.unhoming_color = unhoming_color
        self.size_x = size_x
        self.size_y = size_y


    def homing(self, mouse,x, y, size_x, size_y):

        if (mouse[0] in range(x, x + size_x) and (mouse[1] in range(y, y + size_y))):

            return True
        else:
            return False

    def get_pressed(self, mouse, x, y, event):

        if self.homing(mouse, x, y, self.size_x, self.size_y) and event.type == pygame.MOUSEBUTTONDOWN:

            return True

        else:
            return False 

    def draw_button(self, mouse,x, y, text, event, size = 32, func = None):

        if self.homing(mouse, x, y, self.size_x, self.size_y):
            
            color = self.homing_color

        else:
            color = self.unhoming_color

        pygame.draw.rect(screen, color, (x, y, self.size_x, self.size_y))
        print_text(x + 12 , y + 6,(0,0,0), size, text)
        pygame.display.update()
    

def print_text(x, y, color, size, text):
    font = pygame.font.SysFont(None, size)
    text = font.render(text, True, color)
    screen.blit(text, (x, y))
    pygame.display.update()

def clear():

    pygame.draw.rect(screen, sett.field_color, (0, 77, sett.screen_x, sett.screen_y - 127))
    pygame.display.update()


    draw_groups(440, sett.screen_x - 440, 48, str(0)) # x, size_x, size_y, groups
    # default settings and clear screen
    sett.counter_nodes = 1
    sett.edges = []
    sett.n_edge = []
    sett.nodes = {}
    sett.dist_start = 0
    sett.dist_finish = 0
    sett.dist_choose = False
    sett.dist_button_pr = False
    sett.matrix = []
    sett.text = ''
    sett.dist_label = False

def draw_under():
    pygame.draw.line(screen, (77, 94, 255), [0, sett.screen_y - 50], [sett.screen_x, sett.screen_y - 50], 2)
    pygame.display.update()

def find_under(mouse):

    if mouse[1] in range(sett.screen_y - 75, sett.screen_y):
        return True
    else:
        return False

def draw_top():
    pygame.draw.line(screen, (77, 94, 255), [0, 75], [sett.screen_x, 75], 2)
    pygame.display.update()

def find_top(mouse):

    if mouse[1] in range(0, 105):
        return True
    else:
        return False

def draw_start_position():

    for node in sett.nodes.keys():
        x, y = sett.nodes[node]
        draw_node((x, y), sett.start_node_color, str(node))

    for edge in sett.edges:

        draw_edge(edge[:2], sett.nodes, (0,0,0))

    sett.position_start = True

def draw_node(mouse, color, counter_nodes):
    pygame.draw.circle(screen, color, (mouse[0], mouse[1]), 15)
    print_text(mouse[0] - 7, mouse[1] - 6, (0,0,0), 26, str(counter_nodes))
    pygame.display.update()

def draw_mode(x, y, color, size, text):
    print_text(x, y, color, size, text)

def change_mode(mode):

    if mode == 'node':
        sett.mode = 'edge'
    if mode == 'edge':
        sett.mode = 'node'

def rus_mode():
    if sett.mode == 'node':
        return "Узлы"
    else:
        return "Стороны"
def change_under_mode(mode):
    pygame.draw.rect(screen, sett.field_color, (90, sett.screen_y - 48, 100, 50))
    print_text(94, sett.screen_y - 30, (0,0,0), 30, rus_mode())
    pygame.display.update()

def create_nodes(mouse):
    sett.nodes[sett.counter_nodes] = (mouse[0], mouse[1])

def find_node(nodes, mouse):

    for node in nodes.keys():
        if (mouse[0] in range(nodes[node][0] - 15, nodes[node][0] + 15) and (mouse[1] in range(nodes[node][1] - 15, nodes[node][1] + 15))):
            
            return node
            break

    return None

def draw_edge(edge, nodes, color, x_label = 0, y_label = 0, size_x = 0, size_y = 0):

    
    x1, y1 = nodes[edge[0]]
    x2, y2 = nodes[edge[1]]

    pygame.draw.line(screen, color, [x1,y1], [x2, y2], 2)
    pygame.display.update()

    
    draw_dist_label(x_label, y_label, size_x, size_y)


def draw_groups(x, size_x, size_y, groups):

    pygame.draw.rect(screen, sett.field_color, (x, sett.screen_y - 48, size_x, size_y))
    print_text(x, sett.screen_y - 30, (0,0,0), 30, str(groups))
    pygame.display.update()


def create_matrix(edges, nodes):

    # create empty matrix

    sett.matrix = []

    for i in range(0, len(nodes.keys())):

        sett.matrix.append([])

        for j in range(0, len(nodes.keys())):
            sett.matrix[i].append(0)

    # create full matrix
    for edge in edges:
        dist = edge[2]

        sett.matrix[edge[0] - 1][edge[1] - 1] = dist
        sett.matrix[edge[1] - 1][edge[0] - 1] = dist

    return sett.matrix


def type_dist(event):

    
    if event.type == pygame.KEYDOWN:

        if event.key == pygame.K_RETURN:
            # print('true')
            
            pygame.draw.rect(screen, sett.field_color, (1000, sett.screen_y - 40, 140, 32))# ! 

            pygame.display.update()

            sett.n_edge.append(int(sett.text))

            sett.text = ''
            sett.dist_label = False
            
            correct = True
            for edge in sett.edges:
                
                if sett.n_edge[:2] == edge[:2] or sett.n_edge[:2] == edge[:2][::-1]: 
                    
                    correct = False
                    sett.n_edge = []
                    break


            if correct:
                draw_dist_edge(sett.n_edge, sett.nodes, (0,0,0))
                sett.edges.append(sett.n_edge)   
                sett.n_edge = []
            


        elif event.key == pygame.K_BACKSPACE:
            sett.text = sett.text[:-1]
        else:
            sett.text += event.unicode

    if sett.dist_label:

        draw_dist_label(1000, sett.screen_y - 40, 140, 32) # !

        txt_surface = sett.font.render(sett.text, True, pygame.Color('dodgerblue2'))

        screen.blit(txt_surface, (1005, sett.screen_y - 35)) # !
     
        pygame.display.flip()


def draw_distance(x, y, size, distance): # under

    print_text(x, y, (0,0,0), size, str(distance))


def draw_dist_label(x, y, size_x, size_y):
    # отрисовка внешнего вида label 

    surf = pygame.Surface((size_x, size_y))
    surf.fill((97, 96, 96))
    screen.blit(surf, (x, y))

    input_box = pygame.Rect(x, y, size_x, size_y)
    pygame.draw.rect(screen, pygame.Color('dodgerblue2'), input_box, 2)
    pygame.display.update()


def near_node(mouse):

    for node in sett.nodes.keys():

        if mouse[0] in range(sett.nodes[node][0] - 60, sett.nodes[node][0] + 60) and mouse[1] in range(sett.nodes[node][1] - 60, sett.nodes[node][1] + 60):
            return True
            
    return False


def draw_dist_edge(edge, nodes, color):
    x1, y1 = nodes[edge[0]]
    x2, y2 = nodes[edge[1]]

    x, y = (x1 + x2) // 2, (y1 + y2) // 2

    print_text(x + 10, y + 8, color, 26, str(edge[2]))

# algorithms

def bipartite(matrix, nodes):
    if sett.position_start == False:
        draw_start_position()

    parts = []

    for i in range(0, len(nodes.keys())):
        parts.append(0)

    flag = True
    error = []
    while 0 in parts and flag:
        queue = []
        un = 0
        uk = 0

        for el in range(0, len(parts)):
            if parts[el] == 0:
                queue.append(el + 1)
                uk += 1
                parts[el] = 1
                break
        
        while un != uk:


            for edge in matrix:
                if queue[un] == edge[0]:
                    if parts[edge[1] - 1] == 0:
                        if parts[queue[un] - 1] == 1:
                            parts[edge[1] - 1] = 2
                            queue.append(edge[1])
                            uk += 1

                        if parts[queue[un] - 1] == 2:
                            parts[edge[1] - 1] = 1
                            queue.append(edge[1])
                            uk += 1
                    else:
                        if parts[edge[1] - 1] == parts[queue[un] - 1]:
                            # print("impossible")
                            error = edge
                            flag = False
                            break

                if queue[un] == edge[1]:
                    if parts[edge[0] - 1] == 0:
                        if parts[queue[un] - 1] == 1:
                            parts[edge[0] - 1] = 2
                            queue.append(edge[0])
                            uk += 1

                        if parts[queue[un] - 1] == 2:
                            parts[edge[0] - 1] = 1
                            queue.append(edge[0])
                            uk += 1
                    else:
                        if parts[edge[0] - 1] == parts[queue[un] - 1]:
                            # print("impossible")
                            error = edge
                            flag = False
                            break                

            un += 1
           
    if flag:
        for el in range(0, len(parts)):
            if parts[el] == 1:

                for node in nodes.keys():
                    if node == el + 1:

                        x = nodes[node][0]
                        y = nodes[node][1]

                        draw_node((x, y), (66, 245, 182), str(node))
                        break

    if flag == False:
        for el in range(0, len(parts)):
            if parts[el] == 1:

                for node in nodes.keys():
                    if node == el + 1:

                        x = nodes[node][0]
                        y = nodes[node][1]

                        draw_node((x, y), (245, 59, 59), str(node))

                        break

        draw_edge((error[0], error[1]), nodes, (245, 59, 59))
    sett.position_start = False

def search_in_depth(matrix_, lenth, nodes):
    if sett.position_start == False:
        draw_start_position()

    matrix__ = copy.deepcopy(matrix_) # независимое копирование переменной

    matrix = create_matrix(matrix__, sett.nodes)


    mets = []

    for met in range(0, len(matrix)):
        mets.append(0)

    counter = 0
    while 0 in mets:

        stack = []
        us = -1
        for i in range(0, len(matrix)):

            if (mets[i] == 0):
                stack.append(i + 1)
                us += 1
                break  

        
        t = stack[us]
        mets[t - 1] = 1

        print(stack)
        print(mets)
        # print(us)

        line = []
        line.append(t)
        draw_start = 0
        draw_finish = 1
        while us != -1:


            flag = False
            for i in range(0, len(matrix)):

                if (matrix[t - 1][i] != 0 and mets[i] == 0):
                    
                    us += 1
                    if us >= len(stack):
                        stack.append(i + 1)
                    else:
                        stack[us] = i + 1

                    
                    t = stack[us]
                    line.append(stack[us])            
                    mets[i] = 1
                    flag = True
                    break



            if flag == False:
                mets[t - 1] = 2
                us -= 1
                if us != -1:
                    line.append(stack[us])
                    t = stack[us]

            draw_start_position()
            # for i in range(0, len(line) - 1):
            #     x, x1 = sett.nodes[line[i]][0], sett.nodes[line[i + 1]][0]
            #     y, y1 = sett.nodes[line[i]][1], sett.nodes[line[i+1]][1]

            #     draw_node((x, y), (70, 250, 79), str(line[i]))
            #     draw_node((x1, y1), (70, 250, 79), str(line[i + 1]))

            #     time.sleep(0.2)


            # print(mets)
            if len(line) - 1 == draw_finish:
                x, x1 = sett.nodes[line[draw_start]][0], sett.nodes[line[draw_finish]][0]
                y, y1 = sett.nodes[line[draw_start]][1], sett.nodes[line[draw_finish]][1]


                draw_node((x, y), (70, 250, 79), str(line[draw_start]))
                draw_node((x1, y1), (70, 250, 79), str(line[draw_finish]))
                draw_edge([line[draw_start], line[draw_finish]], sett.nodes, ((70, 250, 79)))
                draw_start += 1
                draw_finish += 1

            time.sleep(0.5)


            #edge, nodes, color
            print(line)

        draw_start_position()
        counter += 1

    # print(matrix)

    sett.position_start = False
    return counter

def search_in_width(matrix, lenth):
    if sett.position_start == False:
        draw_start_position()

    mets = []
    for i in range(0, lenth):
        mets.append(0)

    un = 0
    uk = 0
    
    counter = 0
    queue = []
    while 0 in mets:
        step = 1

        for i in range(0, len(mets)): # выбор первого попавшегося элемента с нулевым знаком в mets
            if mets[i] == 0:
        
                queue.append(i + 1)
                mets[i] = step
                uk += 1
                break

        
        while un != uk: # пока не равен начало и конец
            # el in processing
            t = queue[un]
            xt, yt = sett.nodes[t]

            draw_node((xt, yt), (70, 250, 79), str(t))
            time.sleep(0.5)
            
            flag = False
            # search neibours
            for nei in matrix:
                if nei[0] == t:
                    if mets[nei[1] - 1] == 0:
                        queue.append(nei[1])
                        flag = True
                        mets[nei[1] - 1] = step + 1
                        uk += 1
                        
                if nei[1] == t:
                    if mets[nei[0] - 1] == 0:
                        queue.append(nei[0])
                        flag = True
                        mets[nei[0] - 1] = step + 1
                        uk += 1
            
            for index in range(un, uk):

                node = queue[index]
                x, y = sett.nodes[node]

                draw_node((x, y), (250, 235, 70), str(node))


            if flag: 
                step += 1

            un += 1

            for index in range(0, un):

                node = queue[index]
                x, y = sett.nodes[node]
                draw_node((x, y), sett.start_node_color, str(node))

        counter += 1

    sett.position_start = False
    return counter

def min_dist(start, finish):

    if sett.position_start == False:
        draw_start_position()
   
    print(start, finish)
    print(sett.edges)

    matrix = create_matrix(sett.edges, sett.nodes)

    flag_start = False
    flag_finish = False

    for i in sett.edges:
        for j in i[:2]:
            if start == j:
                flag_start = True
            if finish == j:
                flag_finish = True

    if flag_start == False or flag_finish == False:

        x_start, y_start = sett.nodes[start]
        x_finish, y_finish = sett.nodes[finish]

        pygame.draw.rect(screen, sett.field_color, (500, sett.screen_y - 48, 500, 50))
        print_text(500, sett.screen_y - 30, (0,0,0), 30, "Минимальное расстояние " + "(" + str(start) + "," + str(finish) + ")" + ": ")

        draw_node((x_start, y_start), sett.start_node_color, str(start))
        draw_node((x_finish, y_finish), sett.start_node_color, str(finish))

        result = "Бесконечность"
        draw_distance(813, sett.screen_y - 29, 30, str(result))

        return 5000

    print(matrix)

    visited = []
    dist = []

    for i in range(0, len(matrix)):
        visited.append(False)
        dist.append(5000)

    cur = start
    dist[cur - 1] = 0
    while False in visited:

        for i in range(0, len(visited)):
            # находим соседей вершины которые не были посещены
            if matrix[cur - 1][i] != 0 and visited[i] == False:
                dist[i] = min(dist[cur - 1] + matrix[cur - 1][i], dist[i])

        visited[cur - 1] = True

        # Выбираем минимальный из непомеченых
        mini = 0
        for i in range(0, len(visited)):
            if visited[i] == False:
                mini = dist[i] # поиск первого попашегося из непомеченых
                break
        for i in range(0, len(visited)):
            
            if visited[i] == False and dist[i] <= mini:
                
                mini = dist[i] # поиск минимального из непомеченых
                cur = i + 1 # рассматриваем вершину с минимальным расстоянием до него


    print(dist[finish - 1])


    # find the minimal way 

    t = copy.deepcopy(finish)
    draw = [] # edges which we need to draw
    while (t != start):
        # find neibors of current node
        for i in range(0, len(matrix[t - 1])):
            # find neibors
            if matrix[t - 1][i] != 0:

                # check for correctness of the way
                if dist[t - 1] - matrix[t - 1][i] == dist[i]:
                    draw.append([t, i + 1])
                    t = i + 1 
                    break

    print("draw: " + str(draw))


    # coordinates of start and finish

    x_start, y_start = sett.nodes[start]
    x_finish, y_finish = sett.nodes[finish]

    # print minimal distance in the ground
    pygame.draw.rect(screen, sett.field_color, (500, sett.screen_y - 48, 500, 50))
    print_text(500, sett.screen_y - 30, (0,0,0), 30, "Минимальное расстояние " + "(" + str(start) + "," + str(finish) + ")" + ": ")

    # draw start and finish in normal color
    draw_node((x_start, y_start), sett.start_node_color, str(start))
    draw_node((x_finish, y_finish), sett.start_node_color, str(finish))

    result = dist[finish - 1]
    draw_distance(813, sett.screen_y - 29, 30, str(result))

    # draw minimal way

    for edge in draw:

        # x, y  color, node
        draw_edge(edge, sett.nodes, (108, 242, 63))
        
        for node in edge:
            x, y = sett.nodes[node]
            draw_node((x, y), (73, 245, 185), str(node))

    sett.position_start = False
    print(dist)
    return dist[finish - 1]

