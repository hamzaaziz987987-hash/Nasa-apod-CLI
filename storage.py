# you will need to make a folder on desktop and find its directory then save the images in there and avoid clones/duplicates
from pathlib import Path
from rich.console import Console

console = Console()


class StorageManager:

    #def __init__(self,image , date):          #it does shit with whats its given so theres no need for this because we dont need to save anything

        #self.image= image
        #self.date= date



#this function stores images in a file on the desktop
    def store(self, image_bytes: bytes, date: str):

        desktop = Path.home() / "Desktop" / "nasa_apod"      #im my case path.home() will return C:\Users\Hamza Aziz to start building directory

        year_month = f"{date[:4]}_{date[5:7]}"
        folder = desktop / year_month

        file_path = folder / f"{date}.jpg"     # full file path and shit in f string is the image name


        folder.mkdir(parents=True, exist_ok=True)  #.mkdir() make directory   parents=True makes all mising folders if they dont exist and exist_ok=True prevents a crash if the files allready exist


        if file_path.exists():              #check duplicate by seeing if the (full) path allready exists using .exists()
            console.print("Already downloaded!", style="red")
            return

        # 6. Save image
        file_path.write_bytes(image_bytes)     #write_bytes is for images specifically its wb (write binary) but its the pathlib version that was imported at the top
        console.print(f"Saved: {file_path}", style="green")

