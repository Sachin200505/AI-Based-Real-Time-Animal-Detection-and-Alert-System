import os
import random
import shutil
import cv2

source_dir = "dataset/Animals"  
target_dir = "animal_yolo_dataset"
classes = ["Cheetah", "Jaguar", "Leopard", "Lion", "Tiger"]

for split in ["train", "val"]:
    os.makedirs(f"{target_dir}/{split}/images", exist_ok=True)
    os.makedirs(f"{target_dir}/{split}/labels", exist_ok=True)

class_to_id = {cls: i for i, cls in enumerate(classes)}

train_ratio = 0.8

for cls in classes:
    cls_dir = os.path.join(source_dir, cls)
    images = [f for f in os.listdir(cls_dir) if f.lower().endswith((".jpg", ".png", ".jpeg"))]
    random.shuffle(images)

    split_idx = int(len(images) * train_ratio)
    train_imgs = images[:split_idx]
    val_imgs = images[split_idx:]

    for split, img_list in [("train", train_imgs), ("val", val_imgs)]:
        for img_name in img_list:
            src_path = os.path.join(cls_dir, img_name)
            dst_img_path = os.path.join(target_dir, split, "images", img_name)
            dst_lbl_path = os.path.join(target_dir, split, "labels", img_name.rsplit(".", 1)[0] + ".txt")

            shutil.copy(src_path, dst_img_path)

            img = cv2.imread(src_path)
            h, w, _ = img.shape

            x_center, y_center, bw, bh = 0.5, 0.5, 1.0, 1.0

            with open(dst_lbl_path, "w") as f:
                f.write(f"{class_to_id[cls]} {x_center} {y_center} {bw} {bh}\n")

print("✅ Dataset ready in YOLO format at:", target_dir)
