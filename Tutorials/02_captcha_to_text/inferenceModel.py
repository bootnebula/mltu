import cv2
import typing
import numpy as np
import time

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

def new_func(ImageToWordModel,docno):
    
    wait,driver =test_google_search.step1(docno)
   # test_google_search.step2(driver)

    configs = BaseModelConfigs.load("Models/02_captcha_to_text/202612082157/configs.yaml")

    model = ImageToWordModel(model_path=configs.model_path, char_list=configs.vocab)

    df = pd.read_csv("Models/02_captcha_to_text/202612082157/val1.csv").values.tolist()

    accum_cer = []
    for image_path, label in tqdm(df):
       count=0
       while count<3:
           try:
               image = cv2.imread(image_path.replace("\\", "/"))
               prediction_text = model.predict(image)
               cer = get_cer(prediction_text, label)
               print(f"Image: {image_path}, Label: {label}, Prediction: {prediction_text}, CER: {cer}")
               test_google_search.step2(wait, prediction_text)
               accum_cer.append(cer)
               flag=test_google_search.step3(wait,docno,driver)
               print(f"Flag: {flag}")
               if flag > 0:
                   print(f"got search result {flag}")
                   retryflag=test_google_search.step4(wait,docno,flag) 
                   break
               else:
                   print(f"Failed , retrying... flag: {retryflag}")
                   count += 1   
           except Exception as e:
               count += 1
               print(f"Error in steps: {e}. Retrying...")
    driver.quit()    
    print(f"Average CER: {np.average(accum_cer)}")

if __name__ == "__main__":
    import pandas as pd
    from tqdm import tqdm
    from mltu.configs import BaseModelConfigs
    import test_google_search
    docno = 1134
    while docno <= 1200:
     new_func(ImageToWordModel,docno)
     docno += 1
    
    