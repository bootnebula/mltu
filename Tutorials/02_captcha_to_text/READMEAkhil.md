my dashboard

cd /Users/akhil/Documents/pearl/mltu/Tutorials/02_captcha_to_text && /Users/akhil/Documents/pearl/mltu/.venv/bin/python -m tensorboard.main --logdir Models/02_captcha_to_text --host 127.0.0.1 --port 6006


start training 
cd /Users/akhil/Documents/pearl/mltu/Tutorials/02_captcha_to_text && /Users/akhil/Documents/pearl/mltu/.venv/bin/python train.py

cd /Users/akhil/Documents/pearl/mltu/Tutorials/02_captcha_to_text && /Users/akhil/Documents/pearl/mltu/.venv/bin/python inferenceModel.py


run test
CHROMIUM_BINARY="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  ../../.venv/bin/python test_google_search.py