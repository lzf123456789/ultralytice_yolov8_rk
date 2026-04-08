from ultralytics import YOLO

# 加载预训练的 YOLOv8n 模型
model = YOLO("yolov8n.pt")

# 训练模型
train_results = model.train(
    data="../datasets/dingdang_cat/data.yaml",
    epochs=50,
    imgsz=640,
    workers=4,
    batch=4,
    device="cpu"
)

# 评估模型在验证集上的性能
metrics = model.val()

# 对图像执行目标检测
# results = model("bus.jpg")
# results[0].show()

# 将模型导出为 ONNX 格式
path = model.export(format="onnx")