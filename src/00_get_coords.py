import cv2
import os

INPUT_DIR = r"G:\fish_train_data\images"
img_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

# 读取第一张图
img_path = os.path.join(INPUT_DIR, img_files[0])
img = cv2.imread(img_path)
if img is None:
    print("❌ 读取图片失败，请检查路径！")
    exit()

clone = img.copy()
x_start, y_start, x_end, y_end = 0, 0, 0, 0
cropping = False

def click_and_crop(event, x, y, flags, param):
    global x_start, y_start, x_end, y_end, cropping, clone

    # 鼠标左键按下：记录起点
    if event == cv2.EVENT_LBUTTONDOWN:
        x_start, y_start = x, y
        cropping = True

    # 鼠标拖动：实时画绿色的框
    elif event == cv2.EVENT_MOUSEMOVE:
        if cropping:
            img_copy = clone.copy()
            cv2.rectangle(img_copy, (x_start, y_start), (x, y), (0, 255, 0), 2)
            cv2.imshow("Step 0: Get Coordinates", img_copy)

    # 鼠标左键松开：记录终点，并直接打印坐标！
    elif event == cv2.EVENT_LBUTTONUP:
        x_end, y_end = x, y
        cropping = False
        
        # 自动计算起点、宽、高
        x1 = min(x_start, x_end)
        y1 = min(y_start, y_end)
        x2 = max(x_start, x_end)
        y2 = max(y_start, y_end)
        w = x2 - x1
        h = y2 - y1
        
        print("\n" + "="*40)
        print(f"🎯 完美坐标找到了！请直接复制下面这一行：")
        print(f"CROP_COORDS = ({x1}, {y1}, {w}, {h})")
        print("="*40 + "\n")
        
        # 弹出一个新窗口，给你看看切出来的图完不完整
        if w > 0 and h > 0:
            cropped = clone[y1:y1+h, x1:x1+w]
            cv2.imshow("Preview: Is it perfect?", cropped)

cv2.namedWindow("Step 0: Get Coordinates", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("Step 0: Get Coordinates", click_and_crop)

print("🖱️ 请在弹出的窗口中，按住【鼠标左键】拖动，框选出完整的扇形！")
print("🖱️ 松开鼠标后，终端会立刻打印出坐标，并弹出一个裁剪预览图。")
print("❌ 如果框得不满意，直接重新拖动鼠标重画即可。满意后直接关闭窗口。")

cv2.imshow("Step 0: Get Coordinates", clone)
cv2.waitKey(0)
cv2.destroyAllWindows()