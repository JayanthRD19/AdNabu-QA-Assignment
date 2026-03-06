# AdNabu QA Assignment – Test Cases

**Application Under Test:** https://adnabu-store-assignment1.myshopify.com/  
**Module:** Product Search & Add to Cart  

---

# 1. Product Search Test Cases

| Test Case ID | Title | Preconditions | Test Steps | Expected Result |
|--------------|------|---------------|------------|----------------|
| TC01 | Search with Valid Product Name | User is on homepage | 1. Enter **"Snowboard"** in search bar <br> 2. Press Enter | System displays list of relevant products containing the keyword. |
| TC02 | Search with Partial Product Name | User is on homepage | 1. Enter **"snow"** in search field <br> 2. Press Enter | Products related to the keyword appear in results. |
| TC03 | Search with Non-Existent Product | User is on homepage | 1. Enter **"InvalidItem123!@#"** <br> 2. Press Enter | System displays **"No results found"** message and no product cards appear. |
| TC04 | Search Using Special Characters | User is on homepage | 1. Enter **"@#$%^&*"** <br> 2. Submit search | Application handles input safely and displays no results or appropriate message. |
| TC05 | Empty Search Submission | User is on homepage | 1. Click search button without entering text | System prevents invalid search or reloads page safely without error. |
| TC06 | Search with Long Input String | User is on homepage | 1. Enter a **200+ character string** <br> 2. Submit search | Application handles input without crashing and shows safe response. |

---

# 2. Add to Cart Test Cases

| Test Case ID | Title | Preconditions | Test Steps | Expected Result |
|--------------|------|---------------|------------|----------------|
| TC07 | Add In-Stock Product to Cart | Product is available in stock | 1. Navigate to product page <br> 2. Click **Add to Cart** | Product is added successfully and cart count increases. |
| TC08 | Add Multiple Quantity of Product | Product is available | 1. Select quantity **3** <br> 2. Click **Add to Cart** | Cart reflects correct quantity and total price calculation. |
| TC09 | Attempt to Add Sold-Out Product | Product is marked Sold Out | 1. Open sold-out product page | Add to Cart button is disabled or replaced with **Sold Out**. |
| TC10 | Add Product Without Selecting Required Variant | Product has size/color variants | 1. Click **Add to Cart** without selecting variant | System prompts user to select required variant before adding to cart. |
| TC11 | Add Excessive Quantity | Product is available | 1. Enter quantity **9999** <br> 2. Click **Add to Cart** | System restricts quantity and shows validation message. |
| TC12 | Rapidly Click Add to Cart | Product page open | 1. Click **Add to Cart** multiple times quickly | System prevents duplicate additions and cart count remains accurate. |

---

# Summary

**Total Test Cases:** 12  

- **Product Search:** 6  
- **Add to Cart:** 6  

**Coverage Includes:**
- Positive scenarios  
- Negative scenarios  
- Edge cases  

