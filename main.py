import ctypes
import math
import sys
import pyautogui
from pynput import mouse, keyboard
import pygame
import win32gui
import win32con

start_list = []
end_list = []
screen_width, screen_height = pyautogui.size()
g = -379.106
q = 0.0518718


def power(sx, sy, angle):
    try:
        p = -2 / (g * q) * math.sqrt(
            (-g * (sx ** 2)) / ((2 * math.cos(math.radians(angle)) ** 2) * (math.tan(math.radians(angle)) * sx - sy)))
        p = round(p, 2)
        if p <= 100:
            return p
        else:
            return str(p) + "(Error)"

    except ValueError:
        pass


def admin():  # 获取管理员权限
    def is_admin():
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False

    if not is_admin():
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
        sys.exit()


# 定义鼠标事件回调函数
def on_click(x, y, button, pressed):
    if button == mouse.Button.right and pressed and keyboard.Key.alt_l in current_keys:
        screen.fill((128, 128, 128, 0))
        start_list.clear()
        y = screen_height - y
        start_list.append(x)
        start_list.append(y)
        print(x, y)
        t = font.render("Start: ({}, {})".format(x, y), True, (255, 255, 255, 128))
        screen.blit(t, (10, 20))
        pygame.display.flip()
    elif button == mouse.Button.left and pressed and keyboard.Key.alt_l in current_keys:
        end_list.clear()
        y = screen_height - y
        end_list.append(x)
        end_list.append(y)
        print(x, y)
        t = font.render("End: ({}, {})".format(x, y), True, (255, 255, 255))
        screen.blit(t, (10, 60))
        pygame.display.flip()
    elif button == mouse.Button.middle and pressed and keyboard.Key.alt_l in current_keys:
        direction_x = x
        direction_y = screen_height - y
        delta_x = end_list[0] - start_list[0]
        delta_y = end_list[1] - start_list[1]
        print(direction_x, direction_y)
        angle = round(math.atan2(direction_y - start_list[1], direction_x - start_list[0]) * 180 / math.pi, 0)
        if 90 < angle <= 180:
            game_angle = 180 - angle
        elif -180 < angle < -90:
            game_angle = -180 - angle
        else:
            game_angle = angle
        print(angle)
        print(power(delta_x, delta_y, angle))
        t = font.render("Angle: {}°".format(game_angle), True, (255, 255, 255))
        screen.blit(t, (10, 100))
        t = font.render("Power: {}".format(power(delta_x, delta_y, angle)), True, (255, 255, 255))
        screen.blit(t, (10, 140))
        pygame.display.flip()


def on_press(key):
    if key == keyboard.Key.alt_l:
        current_keys.add(key)
    elif key == keyboard.Key.ctrl_l:
        current_keys.add(key)
    elif key == keyboard.Key.tab and keyboard.Key.ctrl_l in current_keys:
        win32gui.SetWindowPos(hwndx, win32con.HWND_TOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)
    elif key == keyboard.Key.shift_l and keyboard.Key.ctrl_l in current_keys:
        win32gui.SetWindowPos(hwndx, win32con.HWND_NOTOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)


def on_release(key):
    if key == keyboard.Key.alt_l:
        current_keys.remove(key)
    elif key == keyboard.Key.ctrl_l:
        current_keys.remove(key)


# 初始化 Pygame
pygame.init()

# 设置窗口大小和标题
size = (400, 200)
screen = pygame.display.set_mode(size, pygame.RESIZABLE)

# 设置屏幕背景为半透明色
alpha_surface = pygame.Surface(size, pygame.SRCALPHA)
alpha_surface.fill((255, 255, 255, 128))  # 设置 alpha 值为 128，即半透明
new_surface = pygame.Surface(size, pygame.SRCALPHA)
new_surface.fill((255, 255, 255, 0))
pygame.display.set_caption("Shellshocklive")
# 获取窗口句柄
hwndx = win32gui.FindWindow(None, "Shellshocklive")

# 设置字体
font = pygame.font.SysFont("Arial", 33)
fontx = pygame.font.SysFont("Microsoft YaHei", 23)
text = fontx.render(
    "Alt加鼠标右键指定坐标起点\nAlt加鼠标左键指定坐标终点\nAlt加鼠标中键指定角度\nCtrl加Tab置顶窗口\nCtrl加Shift取消置顶窗口\nEnter开始运行",
    True, (255, 255, 255))

# 将文本显示在屏幕中央
text_rect = text.get_rect(center=screen.get_rect().center)
alpha_surface.blit(text, text_rect)

# 更新屏幕显示
screen.blit(alpha_surface, (0, 0))
pygame.display.flip()

current_keys = set()

# 创建键盘鼠标事件监听器
mouse_listener = mouse.Listener(on_click=on_click)
keyboard_listener = keyboard.Listener(on_press=on_press, on_release=on_release)

# 持续显示窗口
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                mouse_listener.start()
                keyboard_listener.start()
