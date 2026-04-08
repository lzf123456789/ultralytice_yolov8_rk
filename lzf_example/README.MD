# YOLOV8 自定义模型使用

## 模型训练

```shell
python3 test.py  #进行模型的训练
```

## 模型预测
```shell
python3 predict.py #利用模型的权重进行简单的预测
```

## 模型导出
### ultralytics/cfg/defalut.yaml
```yaml
# Ultralytics YOLO 🚀, AGPL-3.0 license
# Default training settings and hyperparameters for medium-augmentation COCO training

task: detect  # (str) YOLO task, i.e. detect, segment, classify, pose
mode: train  # (str) YOLO mode, i.e. train, val, predict, export, track, benchmark
# Train settings -------------------------------------------------------------------------------------------------------
model: ./best.pt # (str, optional) path to model file, i.e. yolov8n.pt, yolov8n.yaml
data: ../dataset/dingdang_cat/data.yaml # (str, optional) path to data file, i.e. coco128.yaml
# 上面两个路径是基于执行程序的时的路径决定的。
epochs: 100  # (int) number of epochs to train for
patience: 50  # (int) epochs to wait for no observable improvement for early stopping of train
```

重点注意的是权重和数据集路径 导出的模型是*.torchscript  main分支才会导出*.onnx

### 需要基于/home/lzf/RKNN_PROJECT/ultralytics_yolov8
```shell
export PYTHONPATH=./     #Python 解释器会优先搜索当前目录下的模块，
								#即使该目录不在默认搜索路径中
python ./ultralytics/engine/exporter.py   # 导出对应的模型 这个模型才能够被RKNPU识别到。
```

## 模型转换
```shell
python3 pt2rknn.py ../best_rknnopt.torchscript rv1126b 
```
产生的文件在./model/ 下面

## demo 运行 测试模型能用度
RKNN_PROJECT/rknn_model_zoo/
```shell  
./build-linux.sh -t rv1126b -a aarch64 -d yolov8
scp -r install/rv1126b_linux_aarch64/rknn_yolov8_demo/ root@192.168.8.120:/data/
```

/home/lzf/RKNN_PROJECT/ultralytics_yolov8/
```shell 
scp ./model/yolov8_rv1126b.rknn root@192.168.8.120:/data/demo/model/
```

## device 运行
```shell
 ./rknn_yolov8_demo ./model/yolov8_rv1126b.rknn ./model/2.jpg
```







