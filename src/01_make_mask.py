import cv2
import numpy as np
import os

# 统一路径配置
INPUT_DIR = r"G:\fish_train_data\images"
# 帮你算好的正确宽高！
CROP_COORDS = (489, 242, 1421, 1008)

img_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
first_img_path = os.path.join(INPUT_DIR, img_files[0])
img = cv2.imread(first_img_path)

# 先切出一张完美的底板
x, y, w, h = CROP_COORDS
cropped_base = img[y:y+h, x:x+w]
mask = np.ones_like(cropped_base) * 255 
drawing = False
brush_size = 15 

def paint_eraser(event, ex, ey, flags, param):
    global drawing, cropped_base, mask
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        cv2.circle(cropped_base, (ex, ey), brush_size, (0, 0, 0), -1)
        cv2.circle(mask, (ex, ey), brush_size, (0, 0, 0), -1)
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.circle(cropped_base, (ex, ey), brush_size, (0, 0, 0), -1)
            cv2.circle(mask, (ex, ey), brush_size, (0, 0, 0), -1)
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False

cv2.namedWindow('UI Eraser (Hold Left Mouse to Erase, Press S to Save)')
cv2.setMouseCallback('UI Eraser (Hold Left Mouse to Erase, Press S to Save)', paint_eraser)

print("🖱️ 画面已经按完美尺寸切好了！")
print("🖱️ 请按住鼠标左键，把图上的 1.6m, -20° 等文字全部涂黑！")
print("💾 涂完之后，按键盘上的字母 [S] 键保存遮罩。")

while True:
    cv2.imshow('UI Eraser (Hold Left Mouse to Erase, Press S to Save)', cropped_base)
    k = cv2.waitKey(1) & 0xFF
    if k == ord('s'):
        cv2.imwrite("ui_mask.png", mask)
        print("✅ 遮罩已成功保存为同目录下的 ui_mask.png！")
        break
    elif k == 27:
        break
cv2.destroyAllWindows()