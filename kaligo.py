import random

class GuangfuTravelBot:
    def __init__(self):
        self.attractions = {
            "文化": ["花蓮觀光糖廠", "太巴塱祭祀廣場", "啄木鳥的家 (工藝)"],
            "生態": ["馬太鞍濕地", "大農大富平地森林", "拉藍的家"],
            "美食": ["紅瓦屋老店", "糖廠冰棒", "欣綠農園野菜"]
        }

    def generate_plan(self, days, preference):
        print(f"\n--- 為您量身打造的 {days} 日光復 {preference} 之旅 ---")
        
        # 簡單的邏輯分派
        if days == 1:
            spots = random.sample(self.attractions[preference], 2)
            print(f"【上午】前往 {spots[0]} 感受在地魅力")
            print(f"【午餐】推薦品嚐 {random.choice(self.attractions['美食'])}")
            print(f"【下午】在 {spots[1]} 悠閒散步")
        elif days >= 2:
            print("【第一天】主打糖業歷史與濕地景觀：")
            print(f"  - 景點：{self.attractions['文化'][0]}、{self.attractions['生態'][0]}")
            print("【第二天】主打平地森林與原民文化：")
            print(f"  - 景點：{self.attractions['生態'][1]}、{self.attractions['文化'][1]}")
        
        print("\n*小提示：光復鄉適合騎單車，記得注意防曬和防蚊喔！*")

# --- 執行程式 ---
bot = GuangfuTravelBot()

print("🏨 歡迎使用光復旅遊規劃系統")
user_days = int(input("請問您預計待幾天？(1 或 2): "))
user_pref = input("您偏好的旅遊風格？(文化/生態): ")

if user_pref in ["文化", "生態"]:
    bot.generate_plan(user_days, user_pref)
else:
    print("目前僅提供 '文化' 或 '生態' 模式，請重新執行。")
