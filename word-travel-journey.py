# 文字冒險遊戲 (Text Adventure Game)

# 遊戲世界地圖 (字典)
world = {
    "living_room": {
        "description": "你在客廳。這裡有一張沙發和一台電視。",
        "exits": {"north": "kitchen", "east": "bedroom"},
        "item": None
    },
    "kitchen": {
        "description": "你來到廚房，桌上有一把鑰匙。",
        "exits": {"south": "living_room"},
        "item": "key"
    },
    "bedroom": {
        "description": "你走進臥室，這裡很安靜。",
        "exits": {"west": "living_room", "north": "treasure_room"},
        "item": None
    },
    "treasure_room": {
        "description": "你看到一扇鎖住的門，後面似乎有寶藏。",
        "exits": {"south": "bedroom"},
        "item": "treasure"
    }
}

# 玩家狀態
current_location = "living_room"
inventory = []

# 顯示當前房間資訊
def show_status():
    print("\n📍 你現在在:", current_location)
    print(world[current_location]["description"])
    if world[current_location]["item"]:
        print(f"💡 這裡有: {world[current_location]['item']}")
    print("➡️ 出口有:", ", ".join(world[current_location]["exits"].keys()))
    print("🎒 你的物品:", inventory)

# 遊戲主迴圈
while True:
    show_status()

    # 玩家輸入
    command = input("\n輸入指令 (go [方向] / get [物品] / quit): ").lower().split()

    if len(command) == 0:
        continue

    # 移動指令
    if command[0] == "go":
        if len(command) > 1:
            direction = command[1]
            if direction in world[current_location]["exits"]:
                next_room = world[current_location]["exits"][direction]

                # 如果是寶庫，檢查是否有鑰匙
                if next_room == "treasure_room" and "key" not in inventory:
                    print("🚪 門鎖住了！你需要鑰匙才能進去。")
                else:
                    current_location = next_room
            else:
                print("❌ 那個方向沒有路。")
        else:
            print("⚠️ 請輸入方向 (例如 go north)。")

    # 拿取物品指令
    elif command[0] == "get":
        if len(command) > 1:
            item = command[1]
            if world[current_location]["item"] == item:
                inventory.append(item)
                print(f"✅ 你撿起了 {item}。")
                world[current_location]["item"] = None
            else:
                print("❌ 這裡沒有這個物品。")
        else:
            print("⚠️ 請輸入要拿的物品 (例如 get key)。")

    # 結束遊戲
    elif command[0] == "quit":
        print("👋 遊戲結束，感謝遊玩！")
        break

    # 勝利條件
    if current_location == "treasure_room" and "treasure" in world["treasure_room"]["item"]:
        print("\n🎉 恭喜你！你打開了寶庫，找到傳說中的寶藏！")
        break
