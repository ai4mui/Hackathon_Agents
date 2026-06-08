import yaml

def load_config(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)
    except Exception as e:
        print(f"讀取檔案失敗: {e}")
        return None

# 模擬股票數據
mock_stock_data = {
    "蘋果公司 (AAPL)": {"price": 170.0, "change": -6.5},
    "微軟 (MSFT)": {"price": 400.0, "change": 2.0},
    "特斯拉 (TSLA)": {"price": 175.0, "change": -1.5}
}

def generate_report(config):
    agent_name = config.get('name', '小助手')
    print(f"--- 【{agent_name}】每日報告 ---")
    
    for stock_name, data in mock_stock_data.items():
        current_price = data["price"]
        price_change = data["change"]
        
        print(f"股票名稱: {stock_name}")
        print(f"現時價格: ${current_price}")
        print(f"今日升跌: {price_change}%")
        
        if price_change <= -5.0:
            print("【提示】跌幅超過 5%！您可以考慮買入。")
            
        print("  ------------------------")

if __name__ == "__main__":
    agent_config = load_config('config.yaml')
    if agent_config:
        generate_report(agent_config)