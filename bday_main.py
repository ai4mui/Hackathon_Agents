import yaml
from datetime import datetime

def load_config(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)
    except Exception as e:
        print(f"讀取檔案失敗: {e}")
        return None

birthday_list = {
    "Vincent": "2026-06-10",
    "普通同事A": "2026-07-30",
    "老細大仔": "2026-06-15"
}

def draft_email(name, lang):
    print("  -> 【自動草擬電郵內容】")
    if lang == "en":
        if name == "Vincent":
            print(f"     Subject: Happy Birthday Boss!")
            print(f"     Body: Happy Birthday Vincent! Wishing you a great year ahead and more wealth for the company! 🎂")
        elif "老細" in name:
            print(f"     Subject: Happy Birthday {name}!")
            print(f"     Body: Wishing you a wonderful birthday! 🍰")
        else:
            print(f"     Subject: Happy Birthday {name}!")
            print(f"     Body: Happy Birthday! Wishing you all the best! 🎇🎆")
    else:
        if name == "Vincent":
            print(f"     標題：Happy Birthday 老細！")
            print(f"     內容：Vincent，祝您生日快樂！希望您今年少啲煩惱，公司搵多啲錢！🎂")
        elif "老細" in name:
            print(f"     標題：祝 {name} 生日快樂！")
            print(f"     內容：祝您快高長大，學業進步！🍰")
        else:
            print(f"     標題：Happy Birthday {name}!")
            print(f"     內容：祝您生日快樂！工作順利，身體健康！🎇🎆")
    print("  ------------------------")

def check_birthdays(config, current_date_str):
    lang = config.get('language', 'zh')
    
    print(f"--- 系統提示：今天是 {current_date_str} ---")
    current_date = datetime.strptime(current_date_str, "%Y-%m-%d").date()
    
    for name, date_str in birthday_list.items():
        birthday_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        days_until_birthday = (birthday_date - current_date).days
        
        if days_until_birthday == 0:
            print(f"【提醒】今日係 {name} 生日！")
            draft_email(name, lang)
                
        elif 0 < days_until_birthday <= 7:
            if "老細" in name:
                print(f"【警告】仲有 {days_until_birthday} 日就係 {name} 生日！")
                print("  -> 行動：立即準備購買特別蛋糕！")
                draft_email(name, lang)
            else:
                print(f"【預告】距離 {name} 生日仲有 {days_until_birthday} 日。")
                draft_email(name, lang)

if __name__ == "__main__":
    agent_config = load_config('config.yaml')
    
    if agent_config:
        test_date = "2026-06-10" 
        check_birthdays(agent_config, test_date)