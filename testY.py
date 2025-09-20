import pygame

# 初始化 Pygame
pygame.init()

# 定义一些常量
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
BUTTON_WIDTH = 100
BUTTON_HEIGHT = 50
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
BORDER_WIDTH = 2

# 创建一个屏幕对象
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# 创建一个字体对象
font = pygame.font.Font(None, 36)

# 创建一个按钮矩形
button_rect = pygame.Rect(SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2,
                          SCREEN_HEIGHT // 2 - BUTTON_HEIGHT // 2,
                          BUTTON_WIDTH, BUTTON_HEIGHT)

# 渲染按钮上的文本
text_surface = font.render("Start", True, BLACK)

# 初始化按钮状态
button_down = False

# 渲染屏幕背景和按钮
def draw():
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLACK, button_rect, BORDER_WIDTH)
    if button_down:
        pygame.draw.rect(screen, DARK_GRAY, button_rect)
    else:
        pygame.draw.rect(screen, GRAY, button_rect)
    screen.blit(text_surface, (button_rect.centerx - text_surface.get_width() // 2,
                               button_rect.centery - text_surface.get_height() // 2))
    pygame.display.flip()

# 更新屏幕显示
draw()

# 等待用户单击按钮
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if button_rect.collidepoint(event.pos):
                button_down = True
                draw()
        elif event.type == pygame.MOUSEBUTTONUP:
            if button_down:
                button_down = False
                draw()
                print("hello")