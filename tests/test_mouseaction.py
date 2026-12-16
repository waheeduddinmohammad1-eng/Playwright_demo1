import pytest
from playwright.sync_api import Page,expect


@pytest.mark.skip
def test_mouse_hover(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    pointme=page.locator(".dropbtn")
    pointme.hover()
    # page.locator(".dropdown-content a").nth(0)  #approach 1

    laptop=page.locator(".dropdown-content a:nth-child(2)")  #approach  2
    laptop.hover()

    page.wait_for_timeout(2000)

@pytest.mark.skip
def test_mouse_rightclick(page:Page):
    page.goto("http://swisnl.github.io/jQuery-contextMenu/demo.html")

    button=page.locator(".context-menu-one")
    button.click(button="right")  #Performs right click action - right, left, middle

    page.wait_for_timeout(2000)



@pytest.mark.skip
def test_mouse_doubleclick(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    btncopy=page.locator("button[ondblclick='myFunction1()']")
    btncopy.dblclick()  # perform double click action

    field2=page.locator("#field2")
    expect(field2).to_have_value("Hello World!")

    page.wait_for_timeout(2000)

def test_mouse_draganddrop(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    source=page.locator("#draggable")
    target=page.locator("#droppable")

     #Appraoch1 : manual drag using hover()
    # source.hover()
    # page.mouse.down()
    # target.hover()
    # page.mouse.up()

#Appraoch 2 : drag_to()
    source.drag_to(target)
    
    page.wait_for_timeout(2000)








