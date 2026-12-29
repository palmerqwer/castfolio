"""Flag discrepancies between individual local portraits for visual review."""
import argparse
from pathlib import Path

import signal
import sys


def timeout(signum, frame):
    sys.exit("本地比对超时，请改为目检。")


if __name__ == "__main__" and hasattr(signal, "SIGALRM"):
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(120)

# Initialize the bundled Keras before DeepFace switches to legacy Keras.
import cv2
import tensorflow.keras
from deepface import DeepFace


def describe(path):
    if not path.is_file():
        raise ValueError("文件不存在")
    image = cv2.imread(str(path.resolve()))
    if image is None:
        raise ValueError("图片读取失败")
    faces = DeepFace.represent(img_path=image, model_name="SFace",
                               detector_backend="opencv", align=True, enforce_detection=True)
    if len(faces) != 1:
        raise ValueError("请先选取单人正脸")
    return faces[0]["embedding"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("portraits", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        reference = describe(args.reference)
    except ValueError as error:
        parser.error(f"基准图无法比对，改为目检。{error}")
    for path in args.portraits:
        try:
            candidate = describe(path)
            result = DeepFace.verify(reference, candidate, model_name="SFace",
                                     distance_metric="cosine", silent=True)
        except ValueError:
            print(path.name, "无法可靠检测单人正脸，需目检")
            continue
        label = "未提示明显差异" if result["verified"] else "需复核五官"
        print(path.name, label, f"距离 {result['distance']:.3f}，参考阈值 {result['threshold']:.3f}")


if __name__ == "__main__":
    main()
