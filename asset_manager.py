class GlobalMarket:
    def __init__(self):
        self.store = {"gold": [{"person": "jitin", "qty": 5, "price": 500, "avg": 100},{"person": "saivikas", "qty": 6, "price": 500, "avg": 500/6}],
                      "platinum": [{"person": "navadeep", "qty": 50, "price": 500,"avg":500/50},{"person": "kn", "qty": 6, "price": 500,"avg":500/6}],
                      "silver": [{"person": "satya", "qty": 10, "price": 60,"avg":10/60}]}

    def check_store(self):
        for asset, sellers in self.store.items():
            print("\nAsset name: " + asset.upper())
            for seller_info in sellers:
                for key, value in seller_info.items():
                    print("  " + str(key) + " : " + str(value))



    def check_rates(self, asset):
        if asset in self.store:
            for seller_info in self.store[asset]:
                for key, value in seller_info.items():
                    print(str(key) + " : " + str(value))
        else:
            print("Asset not found in market.")




    def add_to_store(self, asset_name, person, qty, price):
        new_asset = {"person": person, "qty": qty, "price": price, "avg": price / qty}

        if asset_name in self.store:
            updated = False
            for seller_info in self.store[asset_name]:
                if seller_info["person"] == person:
                    seller_info["qty"] += qty
                    seller_info["price"] += price
                    seller_info["avg"] = seller_info["price"] / seller_info["qty"]
                    updated = True
                    break
            if not updated:
                self.store[asset_name].append(new_asset)
        else:
            self.store[asset_name] = [new_asset]




    def buy_asset(self, asset_name, person, qty):
        if asset_name not in self.store:
            print("No such asset found in the store...")
            return

        seller_found = False
        for seller_info in self.store[asset_name]:
            if seller_info["person"] == person:
                seller_found = True

                if qty <= 0:
                    print("Quantity must be positive...")
                    return

                elif qty > seller_info["qty"]:
                    print("Not enough quantity. Seller only has " + str(seller_info["qty"]))
                    return

                elif qty < seller_info["qty"]:
                    removed_price = qty * seller_info.get("avg", seller_info["price"] / seller_info["qty"])
                    seller_info["qty"] -= qty
                    seller_info["price"] -= removed_price
                    if seller_info["qty"] > 0:
                        seller_info["avg"] = seller_info["price"] / seller_info["qty"]
                    print("Purchase successful!")
                    return

                elif qty == seller_info["qty"]:
                    self.store[asset_name].remove(seller_info)
                    print("Purchase successful! Seller removed.")
                    return

        if not seller_found:
            print("No one with the name " + person + " is selling this asset.")



    def buy_suggestion(self, asset_name, qty):
        if qty < 1:
            print("Quantity must be positive.")
            return

        if asset_name not in self.store:
            print("Asset not found in market.")
            return

        avg_list = {}
        for seller_info in self.store[asset_name]:
            name = seller_info["person"]
            avg = seller_info.get("avg", seller_info["price"] / seller_info["qty"])
            avg_list[name] = avg

        if not avg_list:
            print("No sellers available for this asset.")
            return

        sorted_avg = dict(sorted(avg_list.items(), key=lambda x: x[1]))

        print("Suggested order to buy the asset for maximum profit:")
        for seller_name in sorted_avg.keys():
            print("  " + seller_name)

            



market = GlobalMarket()

while True:
    print("\nPress '1' to see all the available items in the market.")
    print("Press '2' to check the rates of a particular asset.")
    print("Press '3' to see buy suggestions.")
    print("Press '4' to buy an asset.")
    print("Press '5' to add an asset to store.")
    print("Press '6' to exit.")



    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Enter a number as per the instructions given above.")
        continue



    if choice == 1:
        market.check_store()



    elif choice == 2:
        asset_name = input("Enter asset name: ").lower()
        market.check_rates(asset_name)



    elif choice == 3:
        asset_name = input("Enter asset name: ").lower()
        try:
            qty = int(input("Enter quantity: "))
        except ValueError:
            print("Quantity must be a number.")
            continue
        market.buy_suggestion(asset_name, qty)



    elif choice == 4:
        asset_name = input("Enter asset name: ").lower()
        person = input("Enter seller name: ").lower()
        try:
            qty = int(input("Enter quantity: "))
        except ValueError:
            print("Quantity must be a number.")
            continue
        market.buy_asset(asset_name, person, qty)



    elif choice == 5:
        asset_name = input("Enter asset name: ").lower()
        person = input("Enter your name: ").lower()
        try:
            qty = int(input("Enter quantity: "))
            price = int(input("Enter price: "))
        except ValueError:
            print("Quantity and price must be numbers.")
            continue
        market.add_to_store(asset_name, person, qty, price)



    elif choice == 6:
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")