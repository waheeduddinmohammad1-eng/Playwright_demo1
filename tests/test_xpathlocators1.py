from playwright.sync_api import Page, expect


def test_xpath_locators(page: Page):
    page.goto("https://demowebshop.tricentis.com/")

    #2. Relative xpath:  //tagname[@attribute='value']

    logo=page.locator("//img[@alt='Tricentis Demo Web Shop']")
    expect(logo).to_be_visible() #assertion for logo visibility
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds

    #3. xpath with contains() function:  //tagname[contains(@attribute,'value')]
    products=page.locator("//h2//a[contains(@href,'computer')]")
    products_count=products.count()
    print("Total products containing 'computer' in href:", products_count)

    expect(products).to_have_count(products_count)
     #assertion for count of products containing 'computer' in href
     #count of products containing 'computer' in href

    print("First computer product:", products.first.text_content()) #print first computer product
    print("Last computer product:", products.last.text_content()) #print last computer product
    print("N_th computer product:", products.nth(2).text_content()) #print second       computer product  


    product_titles=products.all_text_contents() #get all computer product titles
    print("roduct titles:", product_titles) #print all computer product titles

    print("printing all computer product titles using for looping Statement......")
    for i in product_titles:
        print(i) #print all computer product titles using for looping Statement


     #xpath with starts-with() function:  //tagname[starts-with(@attribute,'value')]
    building_products=page.locator("//h2//a[starts-with(@href,'/build')]")
    print("Count of building products:", building_products.count())
    expect(building_products).to_have_count(building_products.count()) #assertion for count of building products


    #xpath with text() function:  
    registration_link=page.locator("//a[text()='Register']")    
    expect(registration_link).to_be_visible() #assertion for registration link text


    #xpath with last() function:  

    googlepluslink=page.locator("//div[@class='column follow-us']//li[last()]")
    expect(googlepluslink).to_have_text("Google+") #assertion for google plus link text

    #xpath with position() function:

    twitterlink=page.locator("//div[@class='column follow-us']//li[position()=2]")
    expect(twitterlink).to_have_text("Twitter") #assertion for twitter link text
    






    









