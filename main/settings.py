import pygame
pygame.init()
screen_x = 1280
screen_y = 720

screen = pygame.display.set_mode((screen_x, screen_y))
main_surface = pygame.Surface((screen_x, screen_y - 125))
field_color = (235, 236, 240)
start_node_color = (77, 109, 250)

position_start = True
counter_nodes = 1
nodes = {}
edges = []
n_edge = []

matrix = []
dist_label = False
text = ''

font = pygame.font.Font(None, 32)

dist_start = 0
dist_finish = 0
dist_choose = False
dist_button_pr = False


mode = "node"
