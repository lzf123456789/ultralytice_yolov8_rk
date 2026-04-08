from ultralytics import YOLO

model = YOLO('/home/lzf/ultralytics/runs/detect/train4/weights/best.pt')
results = model('/home/lzf/RKNN_PROJECT/rknn_model_zoo/examples/yolov8/model/1.jpg')

# 显示结果
for r in results:
    r.save(filename='out.png')
