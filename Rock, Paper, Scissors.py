import random

print("🎮 歡迎來玩剪刀石頭布！")
print("輸入 rock（石頭）、paper（布）、scissors（剪刀）來出拳。")
print("輸入 quit 離開遊戲。\n")

# 遊戲主迴圈
while True:
    # 玩家出拳
    user_choice = input("👉 請出拳: ").lower()

    if user_choice == "quit":
        print("👋 遊戲結束，感謝遊玩！")
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("⚠️ 無效輸入，請輸入 rock/paper/scissors。")
        continue

    # 電腦出拳
    computer_choice = random.choice(["rock", "paper", "scissors"])
    print(f"🧑 你出的是: {user_choice}")
    print(f"🤖 電腦出的是: {computer_choice}")

    # 判斷輸贏
    if user_choice == computer_choice:
        print("😮 平手！\n")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        print("🎉 你贏了！\n")
    else:
        print("😢 你輸了！\n")
