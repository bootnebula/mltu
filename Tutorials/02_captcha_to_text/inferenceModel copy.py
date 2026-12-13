import cv2
import typing
import numpy as np
import numpy as np
import os
from pathlib import Path

from mltu.inferenceModel import OnnxInferenceModel
from mltu.utils.text_utils import ctc_decoder, get_cer

class ImageToWordModel(OnnxInferenceModel):
    def __init__(self, char_list: typing.Union[str, list], *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.char_list = char_list

    def predict(self, image: np.ndarray):
        image = cv2.resize(image, self.input_shapes[0][1:3][::-1])

        image_pred = np.expand_dims(image, axis=0).astype(np.float32)

        preds = self.model.run(self.output_names, {self.input_names[0]: image_pred})[0]

        text = ctc_decoder(preds, self.char_list)[0]

        return text

def main():
    import pandas as pd
    from tqdm import tqdm
    from mltu.configs import BaseModelConfigs

    tutorial_dir = Path(__file__).resolve().parent
    model_dir = tutorial_dir / "Models" / "02_captcha_to_text" / "202612082157"

    configs = BaseModelConfigs.load(str(model_dir / "configs.yaml"))

    model = ImageToWordModel(model_path=configs.model_path, char_list=configs.vocab)

    df = pd.read_csv(model_dir / "val.csv").values.tolist()

    accum_cer = []
    for image_path, label in tqdm(df):
        image_path = Path(str(image_path).replace("\\", os.sep)).resolve()
        image = cv2.imread(str(image_path))

        prediction_text = model.predict(image)

        cer = get_cer(prediction_text, label)
        print(f"Image: {image_path}, Label: {label}, Prediction: {prediction_text}, CER: {cer}")

        accum_cer.append(cer)

    print(f"Average CER: {np.average(accum_cer)}")


if __name__ == "__main__":
    main()