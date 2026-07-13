    import random
    
    target = random.randint(1, 100)  # 隨機產生 1~100 的目標數字
    low, high = 1, 100  # 初始猜測範圍
    attempts = 0  # 記錄猜測次數
    
    print("猜數字遊戲（範圍縮小版）")
    print(f"請猜一個介於 {low} ~ {high} 之間的數字\n")

while True:
    try:
        guess = int(input(f"請輸入你的猜測（{low} ~ {high}）："))  # 取得使用者輸入並轉為整數
    except ValueError:  # 若輸入非數字則提示並重新輸入
        print("請輸入有效數字\n")
        continue

    if guess < low or guess > high:  # 檢查是否超出目前範圍
        print(f"超出範圍，請輸入 {low} ~ {high} 之間的數字\n")
        continue

    attempts += 1  # 猜測次數加 1

    if guess == target:  # 猜中答案
        print(f"🎉 恭喜你猜中了！答案就是 {target}")
        print(f"你總共猜了 {attempts} 次")
        break
    elif guess < target:  # 猜得太小，縮小下限
        low = guess + 1
        print(f"太小了！範圍縮小為 {low} ~ {high}\n")
    else:  # 猜得太大，縮小上限 
        high = guess - 1
        print(f"太大了！範圍縮小為 {low} ~ {high}\n")
