x, y = 400, 300
speed = 5
radius = 20
시작 위치 + 이동 속도 + 크기

font = pygame.font.SysFont(None, 30)
score = 0
텍스트 + 점수

obstacles = []
장애물 여러 개 저장할 리스트

def create_obstacle():
    w = random.randint(30, 80)
    h = random.randint(30, 80)
    ox = random.randint(0, 800 - w)
    oy = -h
    spd = random.randint(4, 10)
    return [ox, oy, w, h, spd]
장애물 하나 만들기

foods = []
먹이 리스트

def create_food():
    fx = random.randint(20, 780)
    fy = -20
    fr = random.randint(10, 20)
    spd = random.randint(2, 6)
먹이 위치 & 크기 & 속도

    color = (
        random.randint(50,255),
        random.randint(50,255),
        random.randint(50,255)
    )
색을 랜덤으로 생성(어두운 색 방지 위해 50 이상)

while running:
게임이 계속 돌아가는 핵심 루프

dt = clock.tick(60) / 1000
FPS 60 유지 + 시간 계산

for event in pygame.event.get():
이벤트 처리 (종료, 키 입력 등)

if event.type == pygame.QUIT:
    running = False
창 닫기

if game_over and event.type == pygame.KEYDOWN:
    if event.key == pygame.K_SPACE:
        running = False
게임오버 상태에서 Space 누르면 종료

keys = pygame.key.get_pressed()
dx, dy = 0, 0
이동량 초기화

if not game_over:
    x += dx
    y += dy
게임 중일 때 이동

for obs in obstacles:
    obs[1] += obs[4]
y += 속도 (아래로 이동)

for food in foods:
    food[1] += food[3]
먹이도 아래로 이동

if food[1] > 600:
    food[:] = create_food()
다시 생성

if player_rect.colliderect(rect):
    game_over = True
닿으면 게임 끝

if game_over:
게임 끝났을 떄