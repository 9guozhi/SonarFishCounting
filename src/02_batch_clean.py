import cv2
import os

# 统一路径配置
INPUT_DIR = r"G:\fish_train_data\images"
OUTPUT_DIR = r"G:\SonarFishCounting_Dual-track_system\data\clean_data" # 建议用一个全新的干净文件夹
MASK_PATH = r"ui_mask.png"
CROP_COORDS = (489, 242, 1421, 1008)

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    mask = cv2.imread(MASK_PATH, cv2.IMREAD_GRAYSCALE)
    if mask is None:
        print("❌ 找不到 ui_mask.png，请先运行步骤一！")
        return
        
    mask_3channel = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    img_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    print(f"🚀 开始终极洗图流水线！共计 {len(img_files)} 张图...")
    x, y, w, h = CROP_COORDS
    success_count = 0
    
    for img_name in img_files:
        img_path = os.path.join(INPUT_DIR, img_name)
        img = cv2.imread(img_path)
        if img is None: continue
            
        # 第一步：物理裁剪 (按照修正后的宽和高)
        cropped_img = img[y:y+h, x:x+w]
        
        # 尺寸安全检查，防止崩溃
        actual_h, actual_w = cropped_img.shape[:2]
        if actual_h != h or actual_w != w:
            print(f"⚠️ 跳过尺寸异常图 [{img_name}]")
            continue
        
        # 第二步：叠加上刚才亲手做的黑白遮罩
        clean_img = cv2.bitwise_and(cropped_img, mask_3channel)
        
        # 第三步：保存纯净图
        save_path = os.path.join(OUTPUT_DIR, img_name)
        cv2.imwrite(save_path, clean_img)
        success_count += 1
        
        if success_count % 100 == 0:
            print(f"   ⏳ 已净化 {success_count} 张...")

    print("=" * 45)
    print(f"🎉 浴火重生！成功找回并净化了 {success_count} 张图！")
    print(f"📁 它们现在躺在: {OUTPUT_DIR}")
    print("=" * 45)

if __name__ == "__main__":
    main()