# Task 1: Test Design - AdNabu Test Store

**Target Application:** [AdNabuTestStore](https://adnabu-store-assignment1.myshopify.com/)  
**Store Password:** `AdNabuQA`  
**Scope:** Product Search and Add to Cart functional testing.

---

## 1. Product Search Test Cases

### TC 01: Successful Search with Valid Product Name (Positive)
*   **Description:** Enter a valid and existing product name (e.g., "Snowboard") in the search bar and submit.
*   **Expected Results:** 
    *   System redirects to the search results page.
    *   A list of products containing the keyword "Snowboard" is displayed.
    *   The search result count (e.g., "13 results found") is shown accurately.

### TC 02: Search with Non-Existent Product Name (Negative)
*   **Description:** Enter a string that does not match any product in the store (e.g., "InvalidItem123!@#") and submit.
*   **Expected Results:** 
    *   System redirects to the search results page.
    *   A friendly error message is displayed (e.g., "No results found for...").
    *   No product cards are visible in the grid.

### TC 03: Empty Search Submission (Edge Case)
*   **Description:** Click on the search icon/button without entering any text in the search input field.
*   **Expected Results:** 
    *   System prevents navigation to a broken page.
    *   Either the search modal remains open with focus on the input, or it reloads the current page without error.

---

## 2. Add to Cart Test Cases

### TC 04: Add In-Stock Product to Cart (Positive)
*   **Description:** Navigate to an in-stock product page and click the "Add to Cart" button.
*   **Expected Results:** 
    *   The product is successfully added to the cart.
    *   A cart drawer or notification opens to confirm the addition.
    *   The cart icon reflects the incremented item count.

### TC 05: Attempt to Add "Sold Out" Product (Negative)
*   **Description:** Navigate to a product marked as "Sold Out" (e.g., "Football Hobby Box") and attempt to add it to the cart.
*   **Expected Results:** 
    *   The "Add to Cart" button is either disabled or replaced with a "Sold Out" label.
    *   User cannot trigger an "Added" event.
    *   No change in the cart item count.

### TC 06: Add Product with Excessive Quantity (Edge Case)
*   **Description:** Navigate to a product page, manually enter a very high quantity (e.g., `9999`) in the quantity field, and click "Add to Cart".
*   **Expected Results:** 
    *   The system displays a validation error (e.g., "You can only add [X] of this item to your cart").
    *   The cart does not allow the addition of more units than are currently in inventory.