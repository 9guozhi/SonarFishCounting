import cv2
import numpy as np
import os

class SonarGateway:
    def __init__(self, crop_coords=None):
        """
        :param crop_coords: (x, y, w, h) 的元组。如果之前用 crop_roi.py 得到了坐标，直接填进来。
        """
        self.crop_coords = crop_coords
        # 路由阈值：高亮度像素占比超过多少认为是“密集”
        # 这个值需要你拿到数据后微调，暂时设为 0.05 (5%)
        self.dense_threshold = 0.05 

    def preprocess(self, raw_img):
        """
        第一步：实时裁剪 ROI。确保模型只看扇形区。
        """
        if self.crop_coords:
            x, y, w, h = self.crop_coords
            cropped = raw_img[y:y+h, x:x+w]
            return cropped
        return raw_img

    def route_decision(self, clean_img):
        """
        第二步：路由判定。
        逻辑：利用声呐图黄色回波亮度高的特性，统计高亮像素占比。
        """
        # 转为灰度图
        gray = cv2.cvtColor(clean_img, cv2.COLOR_BGR2GRAY)
        
        # 二值化：提取黄色高亮部分（阈值通常在 150-200 之间，需根据声呐增益微调）
        _, binary = cv2.threshold(gray, 180, 255, cv2.THRESH_BINARY)
        
        # 计算高亮像素占比
        bright_pixels = np.count_nonzero(binary)
        total_pixels = binary.size
        ratio = bright_pixels / total_pixels
        
        # 决策逻辑
        is_dense = ratio > self.dense_threshold
        return is_dense, ratio

    def process_frame(self, frame):
        """
        主入口：一站式处理
        """
        # 1. 先切掉 UI
        clean_img = self.preprocess(frame)
        
        # 2. 决定走哪条路
        is_dense, score = self.route_decision(clean_img)
        
        if is_dense:
            return "DENSE (CSRNet)", clean_img, score
        else:
            return "SPARSE (CenterNet)", clean_img, score

# ================= 测试运行 =================
if __name__ == "__main__":
    # 假设你之前从脚本得到的坐标是 (220, 100, 600, 500)
    # 这一步你可以先空着，等运行 crop_roi.py 拿到准确值
    my_coords = (220, 100, 600, 500) 
    
    gateway = SonarGateway(crop_coords=my_coords)
    
    # 读取你发给我的那张原始截图测试一下
    test_img = cv2.imread("15_count_HanJie_Re164909_f001184.jpg")
    
    if test_img is not None:
        mode, processed_img, score = gateway.process_frame(test_img)
        print(f"📊 网关决策结果: {mode}")
        print(f"💡 高亮像素占比: {score:.4f}")
        
        # 显示结果看一眼裁剪得对不对
        cv2.imshow("Gateway Output", processed_img)
        cv2.waitKey(0)