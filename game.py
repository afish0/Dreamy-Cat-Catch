# gemini给的提示词
# “我想做一个简单的 Python 小游戏。游戏背景是粉色系的梦幻风格，屏幕上有一只可爱的小猫（玩家控制），
# 通过键盘控制移动。屏幕上会随机出现小鱼，小猫碰到小鱼即得分，同时有几只黑色的怪物猫在随机移动，碰到怪物猫游戏结束。
# 请帮我写出基础的代码框架，并解释如何运行。”

# 游戏核心逻辑
# 这类游戏的底层逻辑通常包含以下几个循环部分：

# 初始化： 设置窗口大小、加载背景图片、加载小猫和小鱼的图标（素材）。
# 事件监听： 捕捉键盘操作（如按下上下左右键，小猫坐标发生变化）。
# 碰撞检测： 判断“小猫坐标”是否与“小鱼坐标”重合，重合则积分加 1，并随机重置小鱼位置。
# 渲染更新： 每一帧刷新屏幕，让小猫、小鱼和怪物猫出现在新的位置。


import pygame
import sys
import random

# 1. 初始化 Pygame
pygame.init()

# 设置窗口尺寸
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("小猫冒险游戏")

# 设置颜色
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)

# 增加一个状态标记
game_over = False

# 进度条设置
bar_x, bar_y = 200, 10
bar_width = 400
bar_height = 20
max_score = 15  # 胜利目标

# 小猫的初始位置
cat_x = 400
cat_y = 300
cat_speed = 5

# 初始化多条鱼（例如 5 条）
fish_list = []
for _ in range(5):
    fish_list.append([random.randint(50, 750), random.randint(50, 550)])
score = 0 # 可以顺便加个分数变量

# 初始化怪物 ---
enemy_x = 600
enemy_y = 400
enemy_speed_x = 3
enemy_speed_y = 3
speed_multiplier = 1.0  # 初始倍率为1

pygame.font.init() # 初始化字体模块
font = pygame.font.SysFont("arial", 32) # 使用 Arial 字体，字号 32

# 2. 游戏主循环
# 加载图片
bg_img = pygame.image.load('background.png')
bg_img = pygame.transform.scale(bg_img, (800, 600)) # 确保背景和窗口一样大

cat_img = pygame.image.load('cat.png')
cat_img = pygame.transform.scale(cat_img, (100, 100)) # 调整图片大小

fish_img = pygame.image.load('fish.png')
fish_img = pygame.transform.scale(fish_img, (80, 80)) # 调整图片大小

enemy_img = pygame.image.load('enemy.png')
enemy_img = pygame.transform.scale(enemy_img, (100, 100)) # 调整怪物图片大小


while True:
    # 1. 事件监听：处理退出
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 如果游戏结束，按空格重置
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_over = False
                score = 0
                # --- 增加这一行，把速度倍率重置 ---
                speed_multiplier = 1.0

                cat_x, cat_y = 400, 300
                
                fish_list = []
                for _ in range(5):
                    fish_list.append([random.randint(50, 750), random.randint(50, 550)])

                # 记得把怪物坐标也稍微重置一下，防止刚开始就被堵死
                enemy_x, enemy_y = 600, 400

    # 2. 逻辑更新：处理移动，键盘控制
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]: cat_x -= cat_speed
        if keys[pygame.K_RIGHT]: cat_x += cat_speed
        if keys[pygame.K_UP]: cat_y -= cat_speed
        if keys[pygame.K_DOWN]: cat_y += cat_speed

    # 限制小猫坐标在 0 到 700 之间（假设小猫图片大小是 100x100，窗口是 800x600）
    cat_x = max(0, min(cat_x, 700))
    cat_y = max(0, min(cat_y, 500))

    # 3. 碰撞检测
    # 创建矩形并自动获取图片大小
    cat_rect = pygame.Rect(cat_x + 50, cat_y + 50, 50, 50)

    # 判断碰撞
    # 遍历列表，检测猫是否碰到某条鱼
    for fish_pos in fish_list[:]: # 使用 [:] 进行副本遍历，方便删除
        fish_rect = pygame.Rect(fish_pos[0] + 25, fish_pos[1] + 25, 40, 40)
        
        if cat_rect.colliderect(fish_rect):
            # 吃到鱼后，把它从列表里移除，并加分
            fish_list.remove(fish_pos)
            score += 1
            speed_multiplier += 0.05 # 稍微提升一点难度
            
            # 补上一条新鱼，让鱼的数量保持不变
            fish_list.append([random.randint(50, 750), random.randint(50, 550)])

            # 在吃到鱼的 if 语句里加上：
            if score >= max_score:
                game_over = True
                # 可以额外加一个文字，比如 "YOU WIN!"

    # 处理怪物移动与碰撞 ---
    # 让怪物自动走动，应用速度倍率
    enemy_x += enemy_speed_x * speed_multiplier
    enemy_y += enemy_speed_y * speed_multiplier

    # 碰到墙壁反弹
    # 怪物反弹逻辑优化
    # 如果碰到左边界且向左走，就反弹
    if enemy_x <= 0: enemy_speed_x = abs(enemy_speed_x)
    # 如果碰到右边界且向右走，就反弹（700 是窗口宽度减去怪物宽度）
    if enemy_x >= 700: enemy_speed_x = -abs(enemy_speed_x)
    if enemy_y <= 0: enemy_speed_y = abs(enemy_speed_y)
    if enemy_y >= 500: enemy_speed_y = -abs(enemy_speed_y)

    if speed_multiplier > 3.0: # 限制最大速度不能超过初始的3倍
        speed_multiplier = 3.0

    # 碰撞检测：判断是否碰到怪物
    if not game_over:
        enemy_rect = pygame.Rect(enemy_x, enemy_y, 100, 100) # 假设怪物是 100x100
        cat_rect = pygame.Rect(cat_x + 50, cat_y + 50, 50, 50) # 复用刚才优化过的碰撞区
        
        if cat_rect.colliderect(enemy_rect):
            # print("噢！被抓住了！游戏结束！")
            score = 0 # 碰到怪物扣分或清零
            cat_x, cat_y = 400, 300 # 重置小猫位置
            game_over = True # 撞到怪物，改变状态


    # 4. 渲染绘制（每一帧只画一次！）
    # screen.fill(WHITE) # 先清屏，但现在我们用背景图覆盖了，所以不需要这行了
    screen.blit(bg_img, (0, 0)) # 画背景
    
    screen.blit(cat_img, (cat_x, cat_y)) # 画猫
    # screen.blit(fish_img, (fish_x, fish_y)) # 画鱼
    for fish_pos in fish_list:
        screen.blit(fish_img, (fish_pos[0], fish_pos[1]))
    screen.blit(enemy_img, (enemy_x, enemy_y)) # 画怪物


    # 绘制进度条容器（空条，灰色）
    pygame.draw.rect(screen, (200, 200, 200), (bar_x, bar_y, bar_width, bar_height))
    
    # 计算当前进度：根据分数占比计算宽度
    # min(score, max_score) 保证进度条不会超过容器
    current_progress = (min(score, max_score) / max_score) * bar_width
    
    # 绘制进度条（颜色设为亮绿色）
    pygame.draw.rect(screen, (50, 205, 50), (bar_x, bar_y, current_progress, bar_height))
    
    # 绘制进度条边框，看起来更精致
    pygame.draw.rect(screen, (0, 0, 0), (bar_x, bar_y, bar_width, bar_height), 2)

    # 只有在游戏运行时显示分数
    score_text = font.render(f"Score: {score}", True, (255, 105, 180))
    screen.blit(score_text, (10, 10))

    # 如果游戏结束
    if game_over:
        if score >= max_score:
            msg = "YOU WIN! Press SPACE to Restart"
            color = (0, 200, 0) # 胜利显示绿色
        else:
            msg = "GAME OVER! Press SPACE to Restart"
            color = (255, 0, 0) # 失败显示红色
            
        over_text = font.render(msg, True, color)
        # 居中显示
        text_rect = over_text.get_rect(center=(400, 300))
        screen.blit(over_text, text_rect)

    # 5. 更新屏幕显示
    pygame.display.flip()
    pygame.time.Clock().tick(60)