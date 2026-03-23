import time

def load_page(driver,url):
    try:
        driver.get(url)

        time.sleep(2)

        html = driver.page_source

        return html
    
    except Exception as e:
        print(f"Error loading {url} : {e}")
        return None
