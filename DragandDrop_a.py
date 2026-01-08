from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.common.action_chains import ActionChains


url = 'https://jqueryui.com/droppable/'
driver = webdriver.Chrome()
driver.maximize_window()
driver.get(url)
# Create the ActionChains Object which will take webdriver as an argument
action = ActionChains(driver)
# Locators for draggable and target object




# ActionChains Drag and Drop
def drag_dropTarget():
        sleep(2)
        driver.switch_to.frame(0)  # switching to frame by index
        source_1_webelement = driver.find_element(By.XPATH,"//div[@id='draggable']")
        target_1_webelement = driver.find_element(By.XPATH,"//div[@id='droppable']")
        action.drag_and_drop(source_1_webelement, target_1_webelement).perform()
        getText = driver.find_element(By.XPATH,"//p[text()='Dropped!']")
        assert getText.text == "Dropped!"
        sleep(30)

def test_executeDragandDrop():
    drag_dropTarget()

def test_executeDragandDropOffset():
    sleep(2)
    driver.switch_to.frame(0)  # switching to frame by index
    source_1_webelement = driver.find_element(By.XPATH, "//div[@id='draggable']")
    action.drag_and_drop_by_offset(source_1_webelement,xoffset=200, yoffset=0).perform()
    sleep(10)

def test_executeDragandDropOffset_700offset():
    sleep(2)
    driver.switch_to.frame(0)  # switching to frame by index
    source_1_webelement = driver.find_element(By.XPATH, "//div[@id='draggable']")
    action.drag_and_drop_by_offset(source_1_webelement,xoffset=800, yoffset=0).perform()
    getText= driver.find_element(By.XPATH,"//div[@id='droppable']/p").text
    assert getText != "Dropped!"
    sleep(10)


