# Scenario: User logs into SauceDemo with username 'standard_user' and password 'secret_sauce'.

## Intent
User logs into SauceDemo with username 'standard_user' and password 'secret_sauce'.

## High-level Steps- Login- Perform primary action- Verify outcome- Logout

## Extracted Keywords
- cart, checkout, clicks, items, button, logs, name, saucedemo, shopping, verifies, adds, aron, code, completion, confirmation

## Relevant Excerpts> Feature: SauceDemoCheckout
> 
> Page: / (Swag Labs)
>   Fields: user_name (text), password (password), login_button (submit)
>   Visible text: "Swag Labs", "Password for all users:secret_sauce"
> 
>   1. Enter user-name: "standard_user"
>   2. Enter password: "secret_sauce"
>   3. Click "Login" input submit
>   4. Form submit
> 
> Page: /inventory.html (Swag Labs)
>   Fields: sort_products (dropdown)
>   Visible text: "Open Menu", "All ItemsDynamic CatalogAboutLogoutReset App State", "Close Menu", "Swag Labs", "Products", "Name (A to Z)Name (A to Z)Name (Z to A)Price (low to high)Price (high to low)", "Name (A to Z)", "Sauce Labs Backpack", "$29.99Add to cart", "$29.99"
> 
>   5. Navigated to /inventory.html
>   6. Verify: "Sauce Labs Backpack
> carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection.
> $29.99
> Add to cart"
>   7. Click "Add to cart" button
>   8. Click "Add to cart" button
>   9. Click "Add to cart" button
>   10. Click "3" a
> 
> Page: /cart.html
>   Visible text: "Open Menu", "Swag Labs", "3", "Your Cart", "QTY", "Description", "1", "Sauce Labs Backpack", "$29.99Remove", "$29.99"
> 
>   11. Navigated to /cart.html
>   12. Click "Continue Shopping" button
> 
> Page: /inventory.html (Swag Labs)
> 
>   13. Navigated to /inventory.html
>   14. Click "Add to cart" button
>   15. Click "4" a
> 
> Page: /cart.html
> 
>   16. Navigated to /cart.html
>   17. Click "Continue Shopping" button
> 
> Page: /inventory.html (Swag Labs)
> 
>   18. Navigated to /inventory.html
>   19. Click "Remove" button
>   20. Click "Add to cart" button
>   21. Click "4" a
> 
> Page: /cart.html
> 
>   22. Navigated to /cart.html
>   23. Click "Checkout" button
> 
> Page: /checkout-step-one.html (Swag Labs)
>   Fields: firstname (text), lastname (text), postalcode (text), continue (submit)
>   Visible text: "Open Menu", "Swag Labs", "4", "Checkout: Your Information", "Cancel", "© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy"
> 
>   24. Navigated to /checkout-step-one.html
>   25. Enter firstName: "aron "
>   26. Enter lastName: "micheal"
>   27. Enter postalCode: "12345"
>   28. Click "Continue" input submit
>   29. Form submit
> 
> Page: /checkout-step-two.html
>   Visible text: "Open Menu", "Swag Labs", "4", "Checkout: Overview", "QTY", "Description", "1", "Sauce Labs Bike Light", "$9.99", "Sauce Labs Onesie"
> 
>   30. Navigated to /checkout-step-two.html
>   31. Click "Finish" button
> 
> Page: /checkout-complete.html
>   Visible text: "Open Menu", "Swag Labs", "Checkout: Complete!", "Back HomeGenerate PDF order", "© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy"
> 
>   32. Navigated to /checkout-complete.html
>   33. Click "Open Menu" button button
>   34. Click "About" a → https://saucelabs.com/
> 
> Page: / (Swag Labs)
> 
>   35. Navigated to /
> 
> Page: /sign-up
>   Visible text: "Already have an account?Log in", "Already have an account?", "Get your free account today. No credit card required", "Sign up with Google", "Sign up with GitHub", "Sign up with email", "By signing up, you agree with the Terms and Conditions and Privacy Policy", "Powering quality at the world's most demanding engineering teams."
> 
>   36. Navigated to /sign-up
> 
> Page: / (Swag Labs)
> 
>   37. Navigated to /
> 
> Page: /checkout-complete.html
> 
>   38. Navigated to /checkout-complete.html
>   39. Click "Open Menu" button button
>   40. Click "Logout" a → #
> 
> Page: / (Swag Labs)
> 
>   41. Navigated to /
> 
> Verifications:
>   - "Sauce Labs Backpack
> carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection.
> $29.99
> Add to cart" on /inventory.html
> 
