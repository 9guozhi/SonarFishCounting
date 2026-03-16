import cv2
import os
import json

# ================= ⚙️ 配置区 =================
# 1. 待标注的密集鱼群图片目录
IMG_DIR = r"C:\SonarFishCounting\data\02_dense_track\images"
# 2. 标注结果保存目录
SAVE_DIR = r"C:\SonarFishCounting\data\02_dense_track\ground_truth"
# ============================================

os.makedirs(SAVE_DIR, exist_ok=True)
current_points = []
img_list = [f for f in os.listdir(IMG_DIR) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]

def mouse_callback(event, x, y, flags, param):
    global current_points, img_cp
    if event == cv2.EVENT_LBUTTONDOWN:
        current_points.append([x, y])
        # 在图上画个显眼的小红点
        cv2.circle(img_cp, (x, y), 3, (0, 0, 255), -1)
        cv2.imshow("Annotator", img_cp)

print("🎮 标注快捷键说明:")
print("   - 左键点击: 标记鱼头/中心")
print("   - [S] 键: 保存当前图并跳到下一张")
print("   - [C] 键: 清除当前所有点（重标）")
print("   - [Q] 键: 退出标注")

for img_name in img_list:
    img_path = os.path.join(IMG_DIR, img_name)
    img = cv2.imread(img_path)
    img_cp = img.copy()
    current_points = []

    cv2.imshow("Annotator", img_cp)
    cv2.setMouseCallback("Annotator", mouse_callback)

    while True:
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            # 保存坐标
            save_path = os.path.join(SAVE_DIR, os.path.splitext(img_name)[0] + ".json")
            with open(save_path, 'w') as f:
                json.dump(current_points, f)
            print(f"✅ 已保存 {len(current_points)} 个点至 {save_path}")
            break
        elif key == ord('c'):
            img_cp = img.copy()
            current_points = []
            cv2.imshow("Annotator", img_cp)
        elif key == ord('q'):
            print("👋 退出标注。")
            exit()

cv2.destroyAllWindows()