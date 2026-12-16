from playwright.sync_api import Page, expect

def test_static_web_Table(page: Page):
   
    page.goto("https://testautomationpractice.blogspot.com/")

    # Locate the table
    table=page.locator("table[name='BookTable'] tbody")
    expect(table).to_be_visible()

    #1. count total number of rows in the table
    rows=table.locator("tr")    #Equal to table[name='BookTable'] tbody tr
    expect(rows).to_have_count(7)  # 1 header row + 6 data rows

    row_count=rows.count()  #get the count of the rows
    print("\nTotal number of rows in the table: ",row_count)

    #2. count total number of columns/headers in the table
    coloumns=table.locator("th")  #Equal to table[name='BookTable'] tbody tr th
    expect(coloumns).to_have_count(4)  # 4 headers

    column_count=coloumns.count()  #get the count of the columns
    print("\nTotal number of columns in the table: ",column_count) #4

    #3. Read all the data from 2nd row of the table
    second_row_cells=rows.nth(2).locator("td")  #nth() index starts from 0, so nth(1) is the 2nd row
    second_row_texts=second_row_cells.all_inner_texts()  #get all the inner texts of the 2nd row
    print("2nd row data===>:", second_row_texts) #['Learn Java', 'Mukesh', 'Java', '500']

    expect(second_row_cells).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])  # 4 columns in the 2nd row

    print("Printing 2nd row data.......")
    for text in second_row_texts:
        print(text)

    #4. Read all the data from the table (Excluding header)
    all_row_data=rows.all()  #get all the rows of the table

    print("Printing data from all the rows and columns.......")
    for row in all_row_data[1:]:  #skip the header row
        cols=row.locator("td").all_inner_texts()  #get all the inner texts of the columns in the row
        print(cols) 

    #5. Print Book names whose author is 'Mukesh'
    print("Printing Books names written By Mukesh........") 
    for row in all_row_data[1:]:  #skip the header row
        author_name=row.locator("td").nth(1).inner_text()  #get the author name from the 2nd column
        if author_name=='Mukesh':
            book_name=row.locator("td").nth(0).inner_text()  #get the book name from the 1st column
            print(f"{author_name} \t {book_name}")

    #6. Calculate total price of all the books
    total_price=0
    for row in all_row_data[1:]:  #skip the header row
        price=row.locator("td").nth(3).inner_text()  #get the price from the 4th column
        total_price+=int(price)  #total_price=total_price+int(price)
    print("Total price:" , total_price)  # 7100




