#you can get an api key from https://api.nasa.gov/ and then paste it in the api_key variable

import requests
import typer
from datetime import datetime
from rich.console import Console
from rich.table import Table

#classes:
from client import NASAClient
from storage import StorageManager

app = typer.Typer()



@app.command(help="Type a date from 1995-06-16 to present day in the YYYY-MM-DD format to"
                       " download an image from the NASA API (duplicates are not allowed).\n"
                  "it will make a folder on your desktop named nasa_apod with the images inside")
def date(date: str):

    try:       #first we see if the input was valid
        parsed_date = datetime.strptime(date, "%Y-%m-%d") #.striptime means String Parse Time and it turns a string into a real datetime object
        if parsed_date < datetime(1995, 6, 16):  #which means things like this can happen
            raise ValueError()
        if parsed_date > datetime.now():
            raise ValueError()
    except ValueError:
        raise typer.BadParameter("Invalid date!")


    api_key = "wJeapwipTtpHAyJhhCPYNbd191lKMe2zmpugizgF"
    url =NASAClient(f"https://api.nasa.gov/planetary/apod?date={date}&api_key={api_key}") #turns into NASAClient obj
    mainurl=(f"https://api.nasa.gov/planetary/apod?date={date}&api_key={api_key}")

    image=url.image()

    storage = StorageManager()
    storage.store(image, date)



    response = requests.get(mainurl, timeout=10).json()

    console = Console()                                                      # to print in colour
    table = Table(title="NASA APOD Result", header_style="bold magenta")     #to build the table

    table.add_column("Field", style="green")
    table.add_column("Value", style="cyan")

    table.add_row("Date",        f"{date}")
    table.add_row("Title",       f"{response['title']}")
    table.add_row("URL",         f"{response["url"]}")

    console.print(table)



if __name__ == "__main__":
    app()


# cd CLI/nasa-image_fetcher-cli
# python main.py 2025-11-16
