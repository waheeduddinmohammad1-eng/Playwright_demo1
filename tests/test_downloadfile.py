from playwright.sync_api import Page,expect
import os

def test_download_file(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")

    page.locator("#inputText").fill("Welcome")
    page.locator("#generateTxt").click() # this will generate a link to download file

    # #Approach 1: Register an event
    # def handle_download(download):
    #     download.save_as("downloads/testfile.txt")

    # page.on("download",handle_download)

    #Approach2: lambda
    page.on("download",lambda download: download.save_as("download/testfile.txt"))

    page.locator("#txtDownloadLink").click() # this will download the file

    page.wait_for_timeout(2000)

    if os.path.exists("download/testfile.txt"):
        print("File Exist")
    else:   
        print ("File does not Exist")
        


