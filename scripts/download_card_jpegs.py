from bs4 import BeautifulSoup
import requests
import os
import re

def clean_filename(name):
    # Remove any characters that aren't allowed in filenames (like / \ : * ? " < > |)
    cleaned = re.sub(r'[\\/*?:"<>|]', "", name).strip()
    return cleaned

def folder_create(images):
    while True:
        folder_name = input("Enter Folder Name:- ")
        if not os.path.exists(folder_name):
            os.mkdir(folder_name)
            break
        print("Folder exists with that name! Try another.")

    download_images(images, folder_name)

def download_images(images, folder_name):
    count = 0
    print(f"Total {len(images)} Images Found!")

    if len(images) != 0:
        for i, image in enumerate(images):
            # 1. Grab the image URL cleanly
            image_link = (
                image.get("data-srcset") or 
                image.get("data-src") or 
                image.get("data-fallback-src") or 
                image.get("src")
            )

            if not image_link:
                continue

            # If data-srcset has multiple URLs (e.g., "img1.png 1x, img2.png 2x"), take the first URL
            image_link = image_link.split()[0]

            # 2. Try to find the Pokemon name from 'alt', 'title', or the URL itself
            raw_name = image.get("alt") or image.get("title")
            
            if not raw_name or len(raw_name.strip()) == 0:
                # Fallback: extract filename from the URL (e.g., ".../pikachu.png" -> "pikachu")
                url_filename = image_link.split("/")[-1].split("?")[0]
                raw_name = os.path.splitext(url_filename)[0]

            file_name = clean_filename(raw_name)
            
            # Final fallback just in case both were completely blank
            if not file_name:
                file_name = f"image_{i+1}"

            # 3. Download and save
            try:
                response = requests.get(image_link)
                # Ensure it's actually an image and not an HTML error page
                if response.status_code == 200 and 'image' in response.headers.get('Content-Type', ''):
                    
                    # Avoid overwriting if two images have the exact same name (e.g., mega forms)
                    file_path = os.path.join(folder_name, f"{file_name}.jpg")
                    counter = 1
                    while os.path.exists(file_path):
                        file_path = os.path.join(folder_name, f"{file_name}_{counter}.jpg")
                        counter += 1

                    with open(file_path, "wb") as f:
                        f.write(response.content)
                    
                    print(f"Saved: {os.path.basename(file_path)}")
                    count += 1
            except Exception as e:
                print(f"Failed to download {image_link}: {e}")

        print(f"\nDone! Total {count} Images Downloaded Out of {len(images)}")

def main(url):
    # Adding a User-Agent helps prevent websites from blocking your script
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    
    soup = BeautifulSoup(r.text, 'html.parser')
    images = soup.find_all('img')
    
    folder_create(images)

url = input("Enter URL:- ")
main(url)
