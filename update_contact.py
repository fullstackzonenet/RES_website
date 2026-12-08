from bs4 import BeautifulSoup

with open('html/contact.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

# Update Hero/Page Title Section
page_header = soup.find(class_='page-header')
if page_header:
    if page_header.h1:
        page_header.h1.string = "Contact Us"
    breadcrumb = page_header.find('ol', class_='breadcrumb')
    if breadcrumb:
        lis = breadcrumb.find_all('li')
        if len(lis) >= 2:
            lis[1].string = "Contact Us"

# Update Contact Information
contact_info = soup.find(class_='contact-info-list')
if contact_info:
    items = contact_info.find_all(class_='contact-info-item')
    if len(items) >= 3:
        # Address
        items[0].h3.string = "Location"
        items[0].p.string = "Islamabad, Pakistan"
        # Phone
        items[1].h3.string = "Phone"
        items[1].p.string = ""
        # Email
        items[2].h3.string = "Email"
        items[2].p.string = "info@residenteservices.com"

# Save changes
with open('html/contact.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))
print("contact.html updated successfully!")
