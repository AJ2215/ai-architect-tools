import os

# 專案名稱
project_name = "高鐵桃園站"

# 建案主資料夾路徑
base_path = os.path.join(
    r"C:\Users\aj221\OneDrive\桌面\AI學習資料夾", project_name
)

# 要建立的子資料夾清單（含次層結構）
folders = [
    "01_基本資料",
    "02_設計構想",
    "03_建築圖面\\建照圖",
    "03_建築圖面\\變更圖",
    "03_建築圖面\\竣工圖",
    "04_法規與送審\\合格文件",
    "05_協力廠商\\結構",
    "05_協力廠商\\水電",
    "05_協力廠商\\消防",
]

# 建立資料夾
for folder in folders:
    full_path = os.path.join(base_path, folder)
    os.makedirs(full_path, exist_ok=True)
    print("✅ 建立完成：", full_path)
