import requests

#this class returns the actual image
class NASAClient:

    def __init__(self, url):

        self.url = url


    def image(self):

        response = requests.get(self.url, timeout=10).json()

        image_url = response["url"]

        image_bytes = requests.get(image_url).content       #this is the actual image     .content has to be used to download the image fr

        return image_bytes

