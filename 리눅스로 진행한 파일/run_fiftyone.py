import fiftyone as fo
from fiftyone import types

dataset = fo.Dataset.from_dir(
    dataset_type=types.ImageClassificationDirectoryTree,
    dataset_dir="/root/data/data/train",
    name='train_dataset'
)
session = fo.launch_app(dataset,remote=True)
print(session.url) #여기로 접속 