import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

Train_Image_Path = os.path.join(BASE_DIR, "images")
Train_Description_Path = BASE_DIR
Clean_Description_Path = os.path.join(BASE_DIR, "processed_data")
Test_Image_Path = os.path.join(BASE_DIR, "images")