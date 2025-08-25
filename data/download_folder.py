import gdown

url = "https://drive.google.com/drive/folders/1NYwLR59GTaYDNccz23biwtvolN_ig5mz"
gdown.download_folder(url, output="outputs", quiet=False, use_cookies=False)
