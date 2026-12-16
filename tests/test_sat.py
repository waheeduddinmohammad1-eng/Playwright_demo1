from playwright.sync_api import Page,expect

def test_example(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    logo=page.locator("img[alt='Tricentis Demo Web Shop']")
    expect(logo).to_be_visible()

    product=page.locator("//h2//a[contains(@href,'computer')]")
    product.count()
    print("Total products are:",product.count())
    print("First computer product is:",product.first.text_content())
    print("Last computer product is:",product.last.text_content())
    print("Nth computer product is:",product.nth(1).text_content())
    print("Nth computer product is:",product.nth(2).text_content())

    product_title=product.all_text_contents()
    print("Product title:",product_title)

    print("printing product title using loop statement")
    for i in product_title:
        print(i)

    building_product=page.locator("//h2//a[starts-with(@href,/build)]")
    print("Count of building products:",building_product.count())

    print("printing building product using loop statement")
    for i in building_product.all_text_contents():
        print(i)
    expect(building_product).to_have_count(building_product.count())







