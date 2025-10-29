import pygame
import sys
import settings as sett
import funcs
from settings import screen
from funcs import Button
import time

pygame.init()
screen.fill(sett.field_color)
pygame.display.update()


button = Button((217, 217, 217), sett.field_color, 120, 40)
button2 = Button((217, 217, 217), sett.field_color, 150, 40)
def main():

    funcs.draw_top()
    funcs.draw_under()
    funcs.print_text(20, 20, (0,0,0), 38, "Сменить режим: ")
    funcs.draw_mode(18, sett.screen_y - 30, (0,0,0), 30, "Режим: " + funcs.rus_mode())
    
    funcs.print_text(250, sett.screen_y - 30, (0,0,0), 30, "Количество групп: 0")


    while True:

        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # if label is active
            if sett.dist_label is True:
                funcs.type_dist(event)
                continue



            if event.type == pygame.MOUSEBUTTONDOWN:
                
                if sett.dist_button_pr is True:

                    # chosing start and finish (min_dist algorithm)
                    if sett.dist_start == 0:


                        sett.dist_start = funcs.find_node(sett.nodes, mouse)

                        if sett.dist_start != None:
                            # changing color of start node    
                            x_start, y_start = sett.nodes[sett.dist_start]

                            funcs.draw_node((x_start, y_start), (80, 242, 242), str(sett.dist_start))

                        else:
                            sett.dist_start = 0
                        continue

                    if sett.dist_finish == 0:
                        sett.dist_finish = funcs.find_node(sett.nodes, mouse)

                        if sett.dist_finish != None:

                        # changing color of finish node
                            # print(x_start, y_start, x_finish, y_finish)
                            x_finish, y_finish = sett.nodes[sett.dist_finish]

                        else:
                            sett.dist_finish = 0
                            continue

                            funcs.draw_node((x_finish, y_finish), (80, 242, 242), str(sett.dist_finish))

                if funcs.find_under(mouse) is False and funcs.find_top(mouse) is False and sett.mode == 'node' and funcs.near_node(mouse) is False:
                    
                    # funcs.create_empty_matrix(sett.nodes)                   
                    funcs.draw_node(mouse, sett.start_node_color, sett.counter_nodes) # draw node
                    # print(sett.edges)
                    pygame.display.update()
                    funcs.create_nodes(mouse)

                    sett.counter_nodes += 1
                   
                    # print(sett.nodes)

                if funcs.find_under(mouse) is False and funcs.find_top(mouse) is False and sett.mode == 'edge' and sett.dist_button_pr is not True:

                    if len(sett.n_edge) == 1 or len(sett.n_edge) == 0: # проверка на правильность
                        node = funcs.find_node(sett.nodes, mouse)
                        if node is not None:
                            sett.n_edge.append(node)




            if len(sett.n_edge) == 2:
                if sett.n_edge[0] == sett.n_edge[1]:
                    sett.n_edge.pop()
                else:
                    
                    funcs.draw_edge(sett.n_edge, sett.nodes, (0,0,0), 1000, sett.screen_y - 40, 140, 32)

                    sett.dist_label = True


            # кнопки режима и очистки и их функции
            if sett.mode == "node":

                if (button.get_pressed(mouse, 250, 12, event)):

                    funcs.change_mode(sett.mode)
                    funcs.change_under_mode(sett.mode)
                    continue 
                    
                button.draw_button(mouse, 250, 12, "Стороны", event, 29)

            if sett.mode == "edge":      

                if (button.get_pressed(mouse, 250, 12, event)):
                   
                    funcs.change_mode(sett.mode)
                    funcs.change_under_mode(sett.mode)
                    continue
                    

                button.draw_button(mouse, 250, 12, "Узлы", event)
 
            button.draw_button(mouse, 370, 12, "Очистить", event, 29) # clear button

            if (button.get_pressed(mouse, 370, 12, event)):

                funcs.clear() # func of cleaning


            button2.draw_button(mouse, 500, 12, "Двудольность", event, 26) # bipartite of graph

            if button2.get_pressed(mouse, 500, 12, event):
                funcs.bipartite(sett.edges, sett.nodes)

            button2.draw_button(mouse, 670, 12, "Поиск в глубину", event, 24) # search in depth

            if button2.get_pressed(mouse, 670, 12, event):
                groups = funcs.search_in_depth(sett.edges, len(sett.nodes.keys()), sett.nodes)
                funcs.draw_groups(440, 50, 50, groups)

            button2.draw_button(mouse, 830, 12, "Поиск в ширину", event, 24) # search in width
            if button2.get_pressed(mouse, 830, 12, event):
                groups = funcs.search_in_width(sett.edges, len(sett.nodes.keys()))
                funcs.draw_groups(440, 50, 50, groups)

            button2.draw_button(mouse, 990, 12, "Расстояние", event, 24)
            if button2.get_pressed(mouse, 990, 12 , event) or sett.dist_button_pr == True:
                
                sett.dist_button_pr = True

                if sett.position_start == False:
                    funcs.draw_start_position()

                if sett.dist_finish != 0 and sett.dist_start != 0:
                    time.sleep(0.1)
                    funcs.min_dist(sett.dist_start, sett.dist_finish)
                    sett.dist_start = 0
                    sett.dist_finish = 0
                    
                    sett.dist_button_pr = False
        
if __name__ == '__main__':
    main()