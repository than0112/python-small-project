import random

def guessing_game():
    """
    這是一個完整的猜數字遊戲函式。
    """
    # 步驟 1: 產生一個 1 到 100 之間的秘密數字
    secret_number = random.randint(1, 100)
    
    # 初始化猜測次數的計數器
    guess_count = 0
    
    print("===============================")
    print("   歡迎來到猜數字遊戲！")
    print("===============================")
    print("我已經想好了一個 1 到 100 之間的數字，你來猜猜看吧！")

    # 步驟 2: 開始一個無限迴圈，直到玩家猜對為止
    while True:
        try:
            # 提示玩家輸入數字
            guess_str = input("\n請輸入你的猜測: ")
            
            # 將輸入的字串轉換成整數
            guess = int(guess_str)
            
            # 每猜一次，計數器就加一
            guess_count += 1

            # 步驟 3: 比較猜測的數字與秘密數字，並提供提示
            if guess < secret_number:
                print("太低了，再試一次！")
            elif guess > secret_number:
                print("太高了，再試一次！")
            else:
                # 步驟 4: 如果猜對了，印出成功訊息並結束遊戲
                print(f"🎉 恭喜你猜對了！答案就是 {secret_number}。")
                print(f"你總共猜了 {guess_count} 次。")
                break  # 跳出 while 迴圈

        except ValueError:
            # 如果玩家輸入的不是數字，就提示錯誤
            print("輸入無效，請確定你輸入的是一個整數。")

# --- 程式執行入口 ---
if __name__ == "__main__":
    guessing_game()
