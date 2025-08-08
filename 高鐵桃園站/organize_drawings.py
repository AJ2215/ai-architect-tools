import os
import shutil
import zipfile

# 設定建案資料夾路徑
project_folder = r"C:\Users\aj221\OneDrive\桌面\AI學習資料夾\高鐵桃園站"
drawings_folder = os.path.join(project_folder, "03_建築圖面")

# 建立對應子分類（依檔名判斷）
分類對應 = {
    "A": "建照圖",
    "B": "變更圖",
    "F": "竣工圖",
    "P": "規劃圖"
}

# 掃描檔案
for file in os.listdir(drawings_folder):
    full_path = os.path.join(drawings_folder, file)
    if os.path.isfile(full_path):
        prefix = file[0].upper()
        category = 分類對應.get(prefix, "未分類")
        target_folder = os.path.join(drawings_folder, category)
        os.makedirs(target_folder, exist_ok=True)

        # 搬移檔案
        shutil.move(full_path, os.path.join(target_folder, file))
        print(f"📂 {file} → 已歸類至：{category}")

# 壓縮整個建案
zip_path = project_folder + ".zip"
with zipfile.ZipFile(zip_path, 'w') as zipf:
    for foldername, subfolders, filenames in os.walk(project_folder):
        for filename in filenames:
            filepath = os.path.join(foldername, filename)
            zipf.write(filepath, os.path.relpath(filepath, project_folder))
print(f"\n🎯 已完成打包：{zip_path}")
