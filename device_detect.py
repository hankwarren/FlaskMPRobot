import os

def is_raspberry_pi() -> bool:
  model_path = "/sys/firmware/devicetree/base/model"
  if os.path.exists(model_path):
    try:
      with open(model_path, "r") as f:
        return "raspberry pi" in f.read().lower()
    except OSError:
      pass
  return False
