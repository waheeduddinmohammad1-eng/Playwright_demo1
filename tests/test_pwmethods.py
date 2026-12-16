from playwright.sync_api import Page, expect
import pytest

def test_comparisionofmethods(page: Page):

    #launch the URL
    page.goto("https://demowebshop.tricentis.com/")

    products=page.locator(".product-title")  # 6 products

    #inner_text() vs text_content() method
    # print("Using inner_text()====> ",products.nth(1).inner_text())  #return actual text
    # print("Using text_content()====> ",products.nth(1).text_content()) #return content with special chars and spaces

    count=products.count()   # get the count of the products
    for i in range(count):
        product_name=products.nth(i).text_content()  #return actual text
        print(product_name.strip())  #strip() method removes the leading and trailing spaces

    # product_name=products.nth(1).inner_text()  #return actual text
    # print("Product name is: ",product_name)

#2) all_inner_text() vs all_text_contents() method
    product_names = products.all_inner_texts()  #return actual text
    product_names = products.all_text_contents()  #return content with special chars and spaces
    print(product_names)  #return list of all the product names
    products_names_trimmed=[text.strip() for text in product_names]  #strip() method removes the leading and trailing spaces
    print(products_names_trimmed)


    # 3) all()
    product_locators = products.all()  #return list of all the product locators
    print(product_locators[0].inner_text())  #return list of all the product locators

    for product_loc in product_locators:
        print(product_loc.inner_text())  #return actual text

    for i in range(len(product_locators)):
        print(product_locators[i].inner_text())  #return actual text


