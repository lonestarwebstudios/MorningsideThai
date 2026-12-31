"""Menu content for the Morningside Thai design preview.

Source: morningsidethai.com food menu page and the Toast online ordering page, read 2026-12-31.
Edit this file for menu changes, then run `python3 build.py`.

Each dish: (name, price, description, protein)
  price   - the price as printed on the restaurant's own menu page, as a string
  protein - True when the dish is made with a choice of protein (printed as "$14.95/+")
"""

IMG = "https://static.spotapps.co/spots/{}/full"  # the restaurant's own photos, hosted by SpotHopper

# key, section name, note under the heading, dishes
MENU = [
    ("apps", "Appetizers", "", [
        ("Crispy Veggie Rolls (2)", "4.95", "Cabbage, glass noodles and mixed vegetables, with homemade sweet and sour sauce.", False),
        ("Soft Spring Rolls (2)", "4.95", "Iceberg lettuce, carrot and Thai noodle, with sweet and sour sauce. Peanut sauce on request.", False),
        ("Soft Spring Rolls with Shrimp (2)", "6.95", "Lettuce, carrot, Thai noodle and steamed shrimp, with sweet and sour and peanut sauce.", False),
        ("Baby Egg Rolls (10)", "6.95", "Vegetables and lean beef with a blend of spices, rolled and fried crisp.", False),
        ("Crispy Shrimp Rolls (4)", "8.95", "Jumbo shrimp with clear noodles, carrot and celery in spring roll paper.", False),
        ("Dumpling", "6.95", "Steamed pork dumplings with fried garlic and ginger dipping sauce. Crispy fried on request.", False),
        ("Chicken Satay", "10.95", "Grilled chicken marinated in yellow curry and coconut milk, with peanut and cucumber sauce. Beef satay $9.95.", False),
        ("Cheese Rolls", "6.95", "Cream cheese wrapped in spring roll paper and fried golden.", False),
        ("Fried Calamari", "8.95", "Squid rings in the house batter, with sweet and sour sauce. Large $10.95.", False),
        ("Fried Chicken Wings", "8.95", "Marinated in a Thai sauce, fried and topped with golden garlic.", False),
        ("Thai Toast (6)", "6.95", "Toast spread with chicken, shrimp, onion and carrot, fried, with peanut and cucumber sauce.", False),
        ("Garlic Eggplant", "7.95", "Sliced eggplant in garlic batter, deep fried.", False),
    ]),
    ("soup", "Soup", "Cup or bowl where two prices are shown.", [
        ("Golden Clear House Soup (24 oz)", "4.00", "Homemade broth with scallions and cilantro.", False),
        ("Tom Kha Gai", "7.00 / 13.00", "Chicken coconut soup with galangal, mushrooms, tomato, scallions and cilantro.", False),
        ("Tom Yum Goong", "8.00 / 15.00", "Spicy, tangy soup with shrimp, mushrooms, tomato, kaffir lime leaf, lemongrass and galangal.", False),
        ("Tom Yum Gai", "7.00 / 13.00", "Spicy, tangy soup with chicken, mushrooms, tomato, kaffir lime leaf, lemongrass and galangal.", False),
        ("Vegetable Soup & Soft Tofu", "6.00 / 11.00", "Clear vegetable broth with soft tofu, cabbage, bean sprouts, glass noodles, broccoli and carrot.", False),
        ("Wonton Soup", "7.00 / 13.00", "House chicken wontons and vegetables in clear broth with scallions, cilantro and fried garlic.", False),
        ("Morningside Chicken Rice Soup (32 oz)", "12.00", "Kao tom gai.", False),
        ("Po-Tak", "19.00", "Hot and sour seafood soup with lime and basil: scallops, shrimp, squid, mussels and imitation crab.", False),
    ]),
    ("salad", "Salad", "", [
        ("Morningside Green Salad", "7.95", "Iceberg, spinach, bean sprouts, carrot, cucumber and tomato with peanut dressing, or ginger on request.", False),
        ("Papaya Salad", "12.95", "Green papaya, green beans and carrot in fresh lime sauce, topped with roasted peanuts. Add grilled shrimp $5 or grilled chicken $4. Vegetarian on request.", False),
        ("Laab", "14.95", "Minced chicken or pork with chili, roasted rice, shallot, cilantro and lime, with lettuce.", False),
        ("Yum Neau (Beef Salad)", "16.95", "Sliced grilled beef with scallions, roasted rice and red onion in lime dressing.", False),
        ("Seafood Salad", "18.95", "Shrimp, scallops, mussels and imitation crab with tomato, red onion and chili lime dressing.", False),
    ]),
    ("curry", "Homemade curries", "Simmered in house coconut curry. Served with jasmine or brown rice.", [
        ("Red Curry", "14.95", "Bamboo shoots, red bell pepper and basil.", True),
        ("Green Curry", "14.95", "Eggplant, green beans, red bell pepper and basil.", True),
        ("Yellow Curry", "14.95", "Milder, with cumin and turmeric, potato, carrot and onion.", True),
        ("Panang Curry", "14.95", "Green beans in a slightly sweet, creamy panang curry.", True),
    ]),
    ("noodles", "Noodles", "Gluten-free on request.", [
        ("Pad Thai", "14.95", "The best seller. Thin rice noodles in tangy tamarind sauce with egg, crispy tofu, bean sprouts, scallions and peanuts.", True),
        ("Pad Se-Iew", "14.95", "Wide rice noodles with egg, broccoli and carrot in soy sauce, tossed in a hot wok.", True),
        ("Pad Kee Mow (Drunken Noodles)", "14.95", "Wide rice noodles with garlic chili paste, onion, green beans, bell pepper, bamboo and basil.", True),
        ("Pad Woon Sen", "14.95", "Glass noodles with egg, onion, carrot, celery, green beans, cabbage, tomato and green onion.", True),
        ("Laad Na", "14.95", "Wide rice noodles with carrot and broccoli under Thai-style gravy.", True),
        ("Curry Noodles", "14.95", "Wide rice noodles in red curry sauce with peanuts, bean sprouts and cilantro.", True),
    ]),
    ("noodlesoup", "Noodle soup", "Thai style.", [
        ("Chicken Noodle Soup", "13.95", "Thin rice noodles, sliced chicken breast and bean sprouts in house chicken broth.", False),
        ("Pork Noodle Soup (Boat Noodle Style)", "13.95", "Thin rice noodles, pork tenderloin, pork meatballs and bean sprouts in Thai-style pork broth.", False),
        ("Beef Noodle Soup", "14.95", "Thin rice noodles, sliced flank steak, beef meatballs and bean sprouts in house beef broth.", False),
        ("Tom Yum Noodle Soup", "15.95", "Rice noodles in tom yum soup with shrimp.", False),
    ]),
    ("entrees", "Entrees", "Served with jasmine or brown rice.", [
        ("Stir-Fried Sweet Basil", "14.95", "Thai basil sauce with mushrooms, green beans, onion and red bell pepper.", True),
        ("Pad Pett", "14.95", "House chili paste with coconut cream, basil and Thai herbs, green beans, bell pepper, bamboo and eggplant.", True),
        ("Pad Prik Khing (Spicy Green Beans)", "14.95", "Crisp green beans in garlic and prik khing paste.", True),
        ("Fresh Ginger", "14.95", "Fresh ginger with green beans, bell pepper, carrot, onion, celery and mushrooms in light ginger sauce.", True),
        ("Cashew Nut", "14.95", "Cashew nut sauce with onion, carrot, scallions and whole roasted cashews.", True),
        ("Lemongrass", "14.95", "Young lemongrass and onion in light brown sauce, topped with jumbo cashews.", True),
        ("Chicken with Peanut Sauce (Pra Rarm)", "15.95", "Grilled chicken breast over steamed spinach, peanut sauce on the side.", False),
        ("Sweet & Sour Chicken", "15.95", "Breaded chicken with pineapple, onion, carrot, tomato and green onion in house sweet and sour sauce.", False),
    ]),
    ("house", "Morningside house specials", "Served with jasmine or brown rice. Gluten-free on request.", [
        ("Drew's Chicken", "16.95", "The house specialty. Lightly battered boneless chicken stir-fried with onion, green beans and bell pepper in sweet basil sauce.", False),
        ("Ground Chicken Basil with Fried Egg", "16.95", "Krapow gai kai dao, the Thai street food favorite: minced chicken in basil sauce with a fried egg.", False),
        ("Crispy Garlic Chicken", "16.95", "Garlic and black pepper chicken fried crisp, with sweet and sour sauce and Thai fish sauce.", False),
        ("Moo Ping", "15.95", "Five marinated grilled pork skewers with sticky rice and chili lime sauce.", False),
        ("Gong Yai Kra Prao", "19.95", "Crispy jumbo shrimp with onion, green beans, bell pepper and fresh basil in house sauce.", False),
        ("Pla Krob Kra Prao (Drew's Fish)", "20.95", "Crispy red snapper with onion, bell pepper, green beans and fresh basil.", False),
        ("Shu She Talay or Red Snapper", "20.95", "Seafood or red snapper in house curry sauce with asparagus and red bell pepper.", False),
        ("Morningside Clay Pot", "17.95", "Steamed shrimp, chicken, green beans, broccoli, carrot and ginger with glass noodles.", False),
        ("Prik-Khing Goong Yai", "19.95", "Crispy jumbo shrimp with prik khing chili paste, asparagus and kaffir lime leaf.", False),
        ("Royal Beef", "23.95", "Flame-grilled steak with pineapple, tomato and green beans in ginger sauce.", False),
        ("Ginger Fish", "20.95", "Crispy red snapper with fresh ginger and vegetables in ginger brown sauce.", False),
        ("Tiger Cry", "23.95", "Grilled steak with tiger cry sauce on the side, tomato and cucumber.", False),
    ]),
    ("rice", "Fried rice", "Brown rice instead: add $2.", [
        ("Thai Fried Rice", "14.95", "House fried rice with egg and scallions, with cucumber and tomato.", True),
        ("Pineapple Fried Rice", "14.95", "Pineapple, egg, cashew, tomato, raisins, scallions and cilantro.", True),
        ("Kee Mow Fried Rice (Basil)", "14.95", "Spicy fried rice with egg, Thai chili, onion, bell pepper, green beans, bamboo and basil.", True),
        ("Tom Yum Fried Rice", "14.95", "Fried rice made with house tom yum paste.", True),
        ("Crab Fried Rice", "19.95", "Street-style fried rice with colossal lump crab, egg, scallions and lime.", False),
    ]),
    ("veggie", "Vegetarian", "", [
        ("Thai Garlic Sauce (Pad Pak Ruam)", "14.95", "Garlic with carrot, cabbage, green beans, broccoli, onion and bell pepper in brown garlic sauce.", False),
        ("Eggplant Basil", "14.95", "Eggplant with fresh basil, onion, bell pepper and green beans.", False),
        ("Happy Bhu-Dha", "14.95", "Bean sprouts, broccoli, green onion and house tofu.", False),
        ("Vegetable Fried Rice", "14.95", "Assorted vegetables fried with egg.", False),
    ]),
    ("sides", "Sides and add-ons", "", [
        ("Jasmine or Brown Rice", "3.00", "", False),
        ("Sticky Rice", "3.50", "", False),
        ("Coconut Sticky Rice", "5.00", "", False),
        ("Fresh Thin Rice Noodle", "5.00", "Steamed.", False),
        ("Curry Sauce or Peanut Sauce (8 oz)", "5.00", "", False),
        ("Steamed Assorted Vegetables", "4.00", "", False),
        ("Cucumber Salad (8 oz)", "6.00", "", False),
        ("Fried Egg", "2.00", "", False),
        ("Homemade Fish Sauce", "1.25", "2 oz. 8 oz is $5.", False),
        ("Add Protein", "3.00", "Tofu or vegetables $3, chicken or pork $4, beef or shrimp $5, combo $7.", False),
    ]),
    ("dessert", "Homemade dessert", "", [
        ("Coconut Sticky Rice with Mango", "9.00", "Seasonal.", False),
        ("Sticky Rice with Coconut Ice Cream", "9.00", "", False),
        ("Coconut or Mango Ice Cream", "4.00", "Homemade. Mango is seasonal.", False),
        ("Thai-Style Fried Bananas", "6.00", "With coconut ice cream, $9.", False),
    ]),
]

PROTEINS = "Chicken, pork, beef, shrimp, tofu, vegetables, crispy pork, roasted duck or combo"

# Lunch special, Monday to Friday 11am to 2:30pm and Saturday 11:30am to 2:30pm (holidays excluded).
LUNCH = [
    ("10.95", ["Pad Thai", "Thai Fried Rice", "Kee Mow Fried Rice", "Green Curry", "Red Curry", "Yellow Curry",
               "Panang Curry", "Stir-Fried Sweet Basil", "Pad Pett", "Pad Prik Khing", "Fresh Ginger", "Thai Garlic Sauce"]),
    ("11.95", ["Ground Chicken Basil"]),
    ("12.95", ["Crispy Garlic Chicken"]),
]

# Party trays from the Toast online ordering page (2026-12-31). Serving sizes are not published.
# (name, note, price)
CATERING = [
    ("Mains", [
        ("Noodle Tray", "Pad Thai and other noodles", 60),
        ("Curry Tray", "", 60),
        ("Fried Rice Tray", "", 60),
        ("Entrees Tray", "", 60),
        ("Chicken Entree Tray", "", 65),
        ("House Special Tray", "", 70),
        ("Crab Fried Rice Tray", "", 85),
    ]),
    ("Starters", [
        ("Crispy Veggie Rolls", "12 pieces", 27),
        ("Pork Crispy Rolls", "12 pieces", 40),
        ("Cheese Rolls", "12 pieces", 20),
        ("Soft Rolls", "12 pieces", 28),
        ("Shrimp Soft Rolls", "12 pieces", 40),
        ("Shrimp Tempura", "20 pieces", 35),
        ("Pork Dumplings", "30 pieces", 40),
        ("Chicken Wings Tray", "", 45),
        ("Green Salad Tray", "with 16 oz dressing", 30),
    ]),
    ("Sides and drinks", [
        ("Jasmine Rice Tray", "from", 17),
        ("Egg Fried Rice Tray", "side", 25),
        ("Steamed Vegetable Tray", "", 18),
        ("Thai Tea", "half gallon", 20),
        ("Thai Coffee", "half gallon", 20),
        ("Thai Green Tea", "half gallon", 20),
        ("Lemonade", "half gallon", 20),
    ]),
]

# Dish photos, by dish name. Paths are on static.spotapps.co (the restaurant's current site).
# Captions come from the photo descriptions on that site; check each against the dish before launch.
PHOTOS = {
    "Pad Thai": "3f/bacd36fdc04ac0b68cfd628d96260d",
    "Yellow Curry": "ee/340f5eb462404d9c0f5e9d5ac0662a",
    "Papaya Salad": "f7/5695ac55194544bdd1b54d3294e2ba",
    "Crab Fried Rice": "53/3f8e6f57fd45869db643ea68a8393f",
    "Coconut Sticky Rice with Mango": "b1/2739d9332a4b279c7d4d3e3cee0c27",
    "Moo Ping": "9e/419419942946399478ae3bff4d9fa0",
    "Gong Yai Kra Prao": "7f/c1af90c88345dc89af95b1385221ad",
    "Green Curry": "d3/1e4dea7f114ff6b6c51feb67e869f7",
    "Pad Se-Iew": "65/fd2f919d674088ab7d21396e6cd5c9",
    "Po-Tak": "74/4ddae200bd47369d28306710e04940",
}

# The six photo cards near the top of the page.
START = ["Pad Thai", "Yellow Curry", "Papaya Salad", "Moo Ping", "Crab Fried Rice", "Coconut Sticky Rice with Mango"]
