from selenium import webdriver  # get webdriver from selenium
from time import sleep
import re  # regex lib
import sys  # for exit

input_choice = str(input("\n-> do you wish to fetch links from an html file? "))

if input_choice == "y" or input_choice == "Y":
    input_file = str(input("\nfile path: "))
    output_file = "./urls.txt"
    
    # extract urls from file
    with open(input_file, "r", encoding="utf-8") as file:
        html_content = file.read()
    
    hrefs = re.findall("href=[\"'](.*?)[\"']", html_content)  # find all text inside all hrefs (urls)
    print(f"\ntotal urls found on page: {len(hrefs)}")
    
    unique_hrefs = sorted(set(hrefs))  # verify and remove duplictes
    print(f"-> unique urls: {len(unique_hrefs)}")
    
    # save urls to urls.txt
    steam_urls_count = 0
    with open(output_file, "w", encoding="utf-8") as out_file:
        for link in unique_hrefs:
            if "steamcommunity" in link:  # save only steam urls
                out_file.write(link + "\n")
                steam_urls_count += 1
    
    print(f"-> steam urls saved to {output_file}: {steam_urls_count}")

elif input_choice == "n" or input_choice == "N":
    print("\n-> reading urls from existing urls.txt file...")

else:
    print("invalid choice. exiting...")
    sys.exit()  # cancel and exit

# read urls from file
with open("./urls.txt", "r", encoding="utf-8") as links_file:
    urls = [line.strip() for line in links_file]  # read all steam workshop links (already filtered)

print(f"-> urls loaded for processing: {len(urls)}")

choice = str(input("-> proceed to automation? "))

if choice == "y" or choice == "Y":
    # automate browser and click
    print("\nstarting browser automation...")
    driver = webdriver.Firefox()
    driver.get("https://steamcommunity.com/login")
    
    input("\n!!! you will need to login manually to continue...\n-> press enter here when you finish logging in ")
    
    for i, url in enumerate(urls, 1):
        print(f"processing {i}/{len(urls)}: {url}")
        driver.get(url)
        
        sleep(2)  # wait 2 second when it loads the page to click sub button (maybe increase to like 5 or 10 if internet speed is low)
        
        try:
            sub_button = driver.find_element("id", "SubscribeItemBtn")  # get sub button id to click
            sub_button.click()
            print(f"win: subscribed successfully")
            sleep(1)  # wait 1 seconds b4 opening another url (so it wont fuck ram)
        except Exception as e:
            print(f"loss: failed to subscribe: {e}")
    
    driver.quit()  # close browser

elif choice == "n" or choice == "N":
    print("\nexiting...")

else:
    print("option not allowed. execute again.")