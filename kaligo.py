def guangfu_tour_guide():
    print("--- 歡迎來到花蓮光復旅遊小助手 ---")
    print("請選擇你感興趣的主題：")
    print("1. 歷史文化  2. 自然生態  3. 網美拍照")
    
    choice = input("請輸入選項 (1-3): ")
    
    recommendations = {
        "1": {
            "title": "文化深度之旅",
            "spots": ["光復糖廠日式宿舍", "太巴塱部落木雕"],
            "desc": "適合喜歡歷史建築與原住民文化的你。"
        },
        "2": {
            "title": "大自然呼吸之旅",
            "spots": ["馬太鞍濕地", "大農大富平地森林"],
            "desc": "適合想要放鬆身心，呼吸新鮮空氣的你。"
        },
        "3": {
            "title": "美景紀錄之旅",
            "spots": ["糖廠冰店", "大農大富楓林大道"],
            "desc": "這些地方拍照超好看，記得帶閃光燈！"
        }
    }
    
    if choice in recommendations:
        rec = recommendations[choice]
        print(f"\n【{rec['title']}】")
        print(f"推薦景點：{', '.join(rec['spots'])}")
        print(f"建議：{rec['desc']}")
    else:
        print("抱歉，請輸入正確的數字選項。")

if __name__ == "__main__":
    guangfu_tour_guide()
