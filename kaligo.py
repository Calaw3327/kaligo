import sys

def start_app():
    # 景點資料庫
    data = {
        "文化": ["花蓮觀光糖廠", "太巴塱部落", "啄木鳥的家"],
        "生態": ["馬太鞍濕地", "大農大富森林", "拉藍的家"]
    }

    print("================================")
    print("   🌟 光復旅遊自動規劃系統 🌟   ")
    print("================================")

    try:
        # 1. 檢查天數輸入是否為數字
        days_input = input("👉 請問您預計旅遊幾天？(請輸入數字): ")
        days = int(days_input) 

        # 2. 檢查偏好
        pref = input("👉 您偏好的風格？(輸入 '文化' 或 '生態'): ").strip()

        if pref not in data:
            print(f"\n❌ 抱歉，目前系統只有 '文化' 或 '生態' 的選項，您輸入的是: {pref}")
            return # 結束函式

        # 3. 邏輯輸出
        print(f"\n✅ 規劃完成！您的 {days} 天 {pref} 之旅：")
        
        if days == 1:
            print(f"- 建議行程：上午前往【{data[pref][0]}】，下午造訪【{data[pref][1]}】。")
        else:
            print(f"- 第一天：深度體驗【{data[pref][0]}】與糖廠冰品。")
            print(f"- 第二天：前往【{data[pref][1]}】享受森林浴與原民午餐。")
            print(f"- 加碼推薦：不要錯過【{data[pref][2]}】！")

    except ValueError:
        print("\n❌ 錯誤：『天數』請輸入數字（例如：1 或 2），不要輸入文字。")
    except Exception as e:
        print(f"\n❌ 發生未知錯誤: {e}")

if __name__ == "__main__":
    start_app()
    input("\n按 Enter 鍵結束程式...") # 防止視窗閃退
