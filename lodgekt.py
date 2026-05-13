from imageai.Detection import ObjectDetection
def detekeat(img):
  detector = ObjectDetection()
  model_path = "yolov3.pt"
  detector.setModelTypeAsYOLOv3()
  detector.setModelPath(model_path)
  detector.loadModel()
  costom=detector.CustomObjects(banana=True,apple=True,sandwich=True,orange=True,broccoli=True,carrot=True,hot_dog=True,pizza=True,donut=True,cake=True)
  detections = detector.detectObjectsFromImage(custom_objects=costom,
    input_image=img,
    output_image_path="output.jpg",
    minimum_percentage_probability=50
)
  return detections
def analyze_objects(detections):
  road_list = []
  print(len(detections))
  if len(detections)>0:
    for eachObject in detections:
      print(eachObject)
      if eachObject["name"] in ["banana","apple","sandwich","orange","broccoli","carrot","hot_dog","pizza","donut","cake"]:
          road_list.append(eachObject["name"])
      else:
        print("error")
  return road_list