import pygame
import win32gui
import win32con

# 初始化 Pygame
pygame.init()

# 设置窗口大小和标题
size = (200, 100)
screen = pygame.display.set_mode(size, pygame.RESIZABLE)

# 设置屏幕背景为半透明色
alpha_surface = pygame.Surface(size, pygame.SRCALPHA)
alpha_surface.fill((255, 255, 255, 128))  # 设置 alpha 值为 128，即半透明
pygame.display.set_caption("Shellshocklive")
# 获取窗口句柄
hwndx = win32gui.FindWindow(None, "Shellshocklive")

# 将 Pygame 窗口置顶
win32gui.SetWindowPos(hwndx, win32con.HWND_TOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)



# 更新屏幕显示
screen.blit(alpha_surface, (0, 0))
pygame.display.flip()

# 持续显示窗口
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.VIDEORESIZE:
            # 当窗口大小发生变化时，重新设置窗口大小和背景
            size = event.size
            screen = pygame.display.set_mode(size, pygame.RESIZABLE)
            alpha_surface = pygame.Surface(size, pygame.SRCALPHA)
            alpha_surface.fill((255, 255, 255, 128))
            screen.blit(alpha_surface, (0, 0))
            # 获取窗口句柄
            hwndx = win32gui.FindWindow(None, "Shellshocklive")
            # 将 Pygame 窗口置顶
            win32gui.SetWindowPos(hwndx, win32con.HWND_TOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)

            pygame.display.flip()


