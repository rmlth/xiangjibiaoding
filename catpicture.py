import cv2
import os

camera = cv2.VideoCapture(1)
i = 0

# 确保目标文件夹存在
save_dir = r'C:\Users\22842\Desktop\xiangjibiaoding\image'
os.makedirs(save_dir, exist_ok=True)

while 1:
    (grabbed, img) = camera.read()
    cv2.imshow('img', img)
    if cv2.waitKey(1) & 0xFF == ord('j'):  # 按j保存一张图片
        i += 1
        u = str(i)
        firename = os.path.join(save_dir, f'img{u}.jpg')
        cv2.imwrite(firename, img)
        print('写入：', firename)
    if cv2.waitKey(1) & 0xFF == ord('q'):  # 按q退出
        break