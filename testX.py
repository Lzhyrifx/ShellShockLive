import pygame

pygame.init()

# 设置窗口大小和标题
size = (200, 100)
screen = pygame.display.set_mode(size, pygame.RESIZABLE)
pygame.display.set_caption("实时更新文本")

# 设置字体
font = pygame.font.Font(None, 36)

# 初始化文本变量
text = "Hello, World!"

# 持续显示窗口
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.VIDEORESIZE:
            # 当窗口大小发生变化时，重新设置窗口大小和字体
            size = event.size
            screen = pygame.display.set_mode(size, pygame.RESIZABLE)
            font = pygame.font.Font(None, size[1] // 2)  # 字体大小为窗口高度的一半

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            # 当按下 ESC 键时，退出程序
            pygame.quit()
            quit()

    # 更新文本变量
    text = "Count: " + str(pygame.time.get_ticks() // 1000)

    # 渲染文本
    text_surface = font.render(text, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=screen.get_rect().center)

    # 将文本显示在屏幕中央
    screen.fill((0, 0, 0))
    screen.blit(text_surface, text_rect)

    # 更新屏幕显示
    pygame.display.flip()
