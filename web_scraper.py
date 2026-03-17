import tkinter as tk
import requests
from bs4 import BeautifulSoup

root = tk.Tk()
root.title("Advanced Web Scraper")
root.geometry("600x500")


label = tk.Label(root, text="Enter URL:")
label.pack(pady=5)

entry = tk.Entry(root, width=60)
entry.pack(pady=5)


output = tk.Text(root, height=20, width=70)
output.pack(pady=10)


def scrape():
    url = entry.get()
    output.delete("1.0", tk.END)

    if not url.startswith("http"):
        url = "https://" + url

    output.insert(tk.END, "Fetching data...\n")
    root.update()

    try:
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            output.insert(tk.END, f"Failed with status code: {response.status_code}")
            return

        soup = BeautifulSoup(response.text, 'html.parser')

        data = []

       
        output.insert(tk.END, "\n--- TITLES ---\n")
        titles = soup.find_all(['h1', 'h2', 'h3'])
        for title in titles:
            text = title.get_text().strip()
            if text:
                data.append(f"TITLE: {text}")
                output.insert(tk.END, text + "\n")

   
        output.insert(tk.END, "\n--- LINKS ---\n")
        links = soup.find_all('a')
        for link in links:
            href = link.get('href')
            if href:
                data.append(f"LINK: {href}")
                output.insert(tk.END, href + "\n")

     
        output.insert(tk.END, "\n--- PARAGRAPHS ---\n")
        paragraphs = soup.find_all('p')
        for p in paragraphs:
            text = p.get_text().strip()
            if text:
                data.append(f"PARAGRAPH: {text}")
                output.insert(tk.END, text + "\n\n")

        with open("scraped_data.txt", "w", encoding="utf-8") as file:
            for item in data:
                file.write(item + "\n")

        output.insert(tk.END, "\n\n✅ Data saved to scraped_data.txt")

    except Exception as e:
        output.insert(tk.END, f"Error: {e}")



button = tk.Button(root, text="Scrape", command=scrape)
button.pack(pady=5)


root.mainloop()